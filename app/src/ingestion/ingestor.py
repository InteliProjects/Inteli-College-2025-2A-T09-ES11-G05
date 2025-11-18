from dataclasses import dataclass
import json
import re
import pandas as pd
from datetime import datetime, timezone
from utils import FilesManager, ThreadManager, logger
from infra import minio, sendgrid, SendGridConfig, ClickHouseClient
from pipeline import Pipeline
from .schema import SchemaGenerator, Schema
from . import sql as SQL
from . import html as HTML
from threading import Lock
from prefect import flow, task


@dataclass()
class Job:
    file_name: str
    object_name: str
    bucket_name: str
    timestamp: int
    schema: Schema | None = None


class Ingestor:
    _lock = Lock()
    _active_jobs: list[Job] = []
    _processed_jobs: list[Job] = []
    _unprocessed_jobs: list[Job] = []

    @staticmethod
    @flow(name="Ingestor Flow")
    def execute(minio_notification: bytes):
        try:
            bucket_name, object_name, file_name, timestamp = (
                Ingestor._get_info_from_data(minio_notification)
            )
            logger.info(
                "Processing file from bucket",
                {
                    "bucket_name": bucket_name,
                    "object_name": object_name,
                    "file_name": file_name,
                    "uploaded_at_bucket_timestamp": timestamp,
                },
            )

            job = Job(file_name, object_name, bucket_name, timestamp)
            with Ingestor._lock:
                Ingestor._active_jobs.append(job)

            file_path = f"{'./ingestion/tmp'}/{timestamp}_{file_name.replace('/', '_').replace(' ', '_')}"

            try:
                Ingestor._download_object(bucket_name, object_name, file_path)
                logger.info(
                    "File downloaded successfully",
                    {"file_path": file_path, "file_name": file_name},
                )
            except Exception as e:
                logger.error(
                    "Failed to download file from MinIO",
                    {
                        "bucket_name": bucket_name,
                        "object_name": object_name,
                        "file_name": file_name,
                        "error": str(e),
                        "error_type": "download_error",
                    },
                )
                with Ingestor._lock:
                    Ingestor._active_jobs.remove(job)
                return

            try:
                df = Ingestor._create_df(file_path)
                logger.info(
                    "DataFrame created successfully",
                    {
                        "file_name": file_name,
                        "rows": len(df),
                        "columns": len(df.columns),
                    },
                )
            except ValueError as e:
                # Erro de formato de arquivo (CSV, etc.)
                if "Unsupported file format" in str(e):
                    logger.error(
                        "File rejected due to unsupported format",
                        {
                            "file_name": file_name,
                            "file_path": file_path,
                            "error": str(e),
                            "error_type": "unsupported_file_format",
                            "supported_formats": ["xlsx", "xls"],
                            "file_extension": (
                                file_name.split(".")[-1].lower()
                                if "." in file_name
                                else "unknown"
                            ),
                            "action": "file_rejected",
                        },
                    )
                else:
                    logger.error(
                        "Failed to create DataFrame from file",
                        {
                            "file_name": file_name,
                            "file_path": file_path,
                            "error": str(e),
                            "error_type": "dataframe_creation_error",
                        },
                    )
                Ingestor._remove_file(file_path)
                with Ingestor._lock:
                    Ingestor._active_jobs.remove(job)
                return
            except Exception as e:
                # Outros erros (pandas, leitura, etc.)
                logger.error(
                    "Unexpected error while creating DataFrame",
                    {
                        "file_name": file_name,
                        "file_path": file_path,
                        "error": str(e),
                        "error_type": "dataframe_unexpected_error",
                    },
                )
                Ingestor._remove_file(file_path)
                with Ingestor._lock:
                    Ingestor._active_jobs.remove(job)
                return

            Ingestor._remove_file(file_path)

            try:
                schema = Ingestor._generate_schema(df)
                job.schema = schema
                logger.info(
                    "Schema generated successfully",
                    {
                        "file_name": file_name,
                        "schema_valid": schema.is_valid,
                        "schema_tag": schema.tag.value if schema.tag else None,
                    },
                )
            except Exception as e:
                logger.error(
                    "Failed to generate schema for file",
                    {
                        "file_name": file_name,
                        "error": str(e),
                        "error_type": "schema_generation_error",
                    },
                )
                with Ingestor._lock:
                    Ingestor._active_jobs.remove(job)
                return

            if not schema.is_valid or not schema.tag:
                logger.warning(
                    "File schema is invalid or has no tag",
                    {
                        "file_name": file_name,
                        "schema_valid": schema.is_valid,
                        "schema_tag": schema.tag.value if schema.tag else None,
                        "schema_errors": (
                            schema.errors if hasattr(schema, "errors") else []
                        ),
                    },
                )
                with Ingestor._lock:
                    Ingestor._unprocessed_jobs.append(job)
            else:
                try:
                    with Ingestor._lock:
                        Ingestor._processed_jobs.append(job)
                    rows = Ingestor._get_olap_format_rows(
                        df, schema.tag.value, timestamp
                    )
                    Ingestor._insert_data_into_clickhouse(rows)
                    logger.info(
                        "File processed and inserted into ClickHouse successfully",
                        {
                            "file_name": file_name,
                            "rows_inserted": len(rows),
                            "schema_tag": schema.tag.value,
                        },
                    )
                except Exception as e:
                    logger.error(
                        "Failed to process or insert data into ClickHouse",
                        {
                            "file_name": file_name,
                            "error": str(e),
                            "error_type": "data_processing_error",
                        },
                    )

            with Ingestor._lock:
                Ingestor._active_jobs.remove(job)
                if not Ingestor._active_jobs:
                    ThreadManager.create_thread(
                        Ingestor._send_report_email,
                        unprocessed_jobs=Ingestor._unprocessed_jobs.copy(),
                        processed_jobs=Ingestor._processed_jobs.copy(),
                    )
                    if Ingestor._processed_jobs:
                        ThreadManager.create_thread(Ingestor._execute_pipeline)
                    if Ingestor._unprocessed_jobs:
                        ThreadManager.create_thread(
                            Ingestor._remove_unprocessed_files,
                            bucket_name=bucket_name,
                            unprocessed_jobs=Ingestor._unprocessed_jobs.copy(),
                        )
                    Ingestor._processed_jobs.clear()
                    Ingestor._unprocessed_jobs.clear()

        except Exception as e:
            logger.critical(
                "Unexpected error in ingestor flow",
                {
                    "error": str(e),
                    "error_type": "ingestor_critical_error",
                    "notification_data": (
                        minio_notification.decode("utf-8")
                        if minio_notification
                        else None
                    ),
                },
            )

    @staticmethod
    @task(
        name="Extract metadata from MinIO notification",
        description="Extract bucket name, object name, file name and timestamp from MinIO notification.",
        tags=["minio"],
    )
    def _get_info_from_data(minio_notification: bytes) -> tuple[str, str, str, int]:
        data = json.loads(minio_notification.decode("utf-8"))
        logger.info("Extracting information from MinIO notification", {"data": data})

        key = data["Key"]
        bucket_name, object_name = key.split("/", 1)
        file_name = object_name.rsplit("/", 1)[-1]

        timestamp = data["Records"][0]["eventTime"]
        timestamp = datetime.fromisoformat(timestamp)
        timestamp = int(timestamp.replace(tzinfo=timezone.utc).timestamp())

        logger.info(
            "Extracted information from MinIO notification",
            {
                "bucket_name": bucket_name,
                "object_name": object_name,
                "file_name": file_name,
                "timestamp": timestamp,
            },
        )
        return bucket_name, object_name, file_name, timestamp

    @staticmethod
    @task(
        name="Send report email",
        description="Send a report email with the list of processed and unprocessed files.",
        tags=["email"],
    )
    def _send_report_email(unprocessed_jobs: list[Job], processed_jobs: list[Job]):
        html = HTML.ReportEmail.get(
            invalid_files=[
                (job.file_name, job.bucket_name, job.schema)
                for job in unprocessed_jobs
                if job.schema
            ],
            valid_files=[(job.file_name, job.bucket_name) for job in processed_jobs],
        )
        sendgrid.send_email(
            SendGridConfig.warning_email,
            "Relatório de Processamento de Arquivos",
            html=html,
        )

    @staticmethod
    @task(
        name="Create dataframe",
        description="Create a pandas DataFrame from the given Excel file.",
        tags=["dataframe", "file"],
    )
    def _create_df(file_path: str) -> pd.DataFrame:
        # Verificar extensão do arquivo ANTES de logar qualquer coisa
        file_extension = (
            file_path.split(".")[-1].lower() if "." in file_path else "unknown"
        )

        if file_extension not in ["xlsx", "xls"]:
            logger.error(
                "Unsupported file format detected",
                {
                    "file_path": file_path,
                    "file_extension": file_extension,
                    "supported_formats": ["xlsx", "xls"],
                    "error_type": "unsupported_file_format",
                },
            )
            raise ValueError(
                f"Unsupported file format: {file_extension}. Only Excel files (.xlsx, .xls) are supported."
            )

        logger.info(
            "Creating DataFrame from Excel file",
            {"file_path": file_path, "file_extension": file_extension},
        )

        try:
            df = pd.read_excel(file_path, engine="calamine")
            df.columns = df.columns.str.strip()

            def fix_unicode_escapes(text):
                if not isinstance(text, str):
                    return text
                text = re.sub(
                    r"\\+U([0-9A-F]{4})", lambda m: chr(int(m.group(1), 16)), text
                )
                text = re.sub(r"\\([0-9A-Za-z])", r"/", text)
                text = re.sub(r"\\+\'", "'", text)
                text = re.sub(r'(?<!\\)"', r'\\"', text)
                text = re.sub(r'\\(?![ntr"\\u])', "", text)
                text = text.replace('"', '"')
                return text

            for col in df.columns:
                df[col] = df[col].apply(fix_unicode_escapes)

            logger.info(
                "Created DataFrame from Excel file",
                {"file_path": file_path, "columns": df.columns.tolist()},
            )
            return df

        except Exception as e:
            # Re-raise com mais contexto
            raise Exception(f"Failed to read Excel file '{file_path}': {str(e)}")

    @staticmethod
    @task(
        name="Remove temporary file",
        description="Remove the temporary file used to create the DataFrame.",
        tags=["file"],
    )
    def _remove_file(file_path: str):
        FilesManager.remove_file(file_path)

    @staticmethod
    @task(
        name="Generate schema",
        description="Generate the schema for the given DataFrame.",
        tags=["schema"],
    )
    def _generate_schema(df: pd.DataFrame) -> Schema:
        return SchemaGenerator.generate(df)

    @staticmethod
    @task(
        name="Get OLAP format rows",
        description="Transform the dataframe into OLAP format rows.",
        tags=["olap", "transformation", "dataframe"],
    )
    def _get_olap_format_rows(df: pd.DataFrame, tag: str, timestamp: int) -> list[dict]:
        logger.info(
            "Transforming DataFrame into OLAP format rows",
            {"tag": tag, "timestamp": timestamp},
        )
        dw_df = pd.DataFrame()
        dw_df["data_value"] = df.apply(
            lambda row: row.to_json(force_ascii=False), axis=1
        )
        dw_df["timestamp"] = timestamp
        dw_df["data_tag"] = tag
        rows = dw_df.to_dict(orient="records")
        logger.info(
            "Transformed DataFrame into OLAP format rows",
            {"tag": tag, "timestamp": timestamp, "rows_count": len(rows)},
        )
        return rows

    @staticmethod
    @task(
        name="Insert data into ClickHouse",
        description="Insert the given rows into the ClickHouse raw table.",
        tags=["clickhouse"],
    )
    def _insert_data_into_clickhouse(rows: list[dict]):
        try:
            logger.info("Inserting data into ClickHouse", {"rows_count": len(rows)})
            clickhouse = ClickHouseClient()
            clickhouse.inject_sql(SQL.InsertInRawData.get(rows))
            clickhouse.close()
            logger.info(
                "Data inserted into ClickHouse successfully", {"rows_count": len(rows)}
            )
        except Exception as e:
            logger.error(
                "Failed to insert data into ClickHouse",
                {
                    "rows_count": len(rows),
                    "error": str(e),
                    "error_type": "clickhouse_insertion_error",
                },
            )
            raise

    @staticmethod
    @task(
        name="Execute data pipeline",
        description="Execute the data transformation pipeline after all files have been processed.",
        tags=["pipeline"],
    )
    def _execute_pipeline():
        Pipeline.execute()
        pass

    @staticmethod
    @task(
        name="Remove unprocessed files from MinIO",
        description="Remove files that could not be processed from the MinIO bucket.",
        tags=["minio", "schema", "unprocessed"],
    )
    def _remove_unprocessed_files(bucket_name: str, unprocessed_jobs: list[Job]):
        minio.remove_objects(
            bucket_name=bucket_name,
            object_names=[job.object_name for job in unprocessed_jobs],
        )

    @staticmethod
    @task(
        name="Download object from MinIO",
        description="Download an specified object from MinIO to a local file path.",
        tags=["minio", "file", "download"],
    )
    def _download_object(bucket_name: str, object_name: str, file_path: str):
        minio.download_object(
            bucket_name=bucket_name, object_name=object_name, file_path=file_path
        )
