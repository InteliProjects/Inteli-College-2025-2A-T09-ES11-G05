from infra import ClickHouseClient
from utils import logger


class RemovalOfInvalidCharacters:
    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting removal of invalid characters process", {"incremental": incremental})
        
        try:
            if incremental:
                logger.info("Appending data for invalid characters removal", {"source": "raw_data_remove_columns", "target": "raw_data_null_data_transformation"})
                clickhouse.append_data_from_table(
                    "raw_data_remove_columns", "raw_data_null_data_transformation"
                )
            else:
                logger.info("Copying table for invalid characters removal", {"source": "raw_data_remove_columns", "target": "raw_data_null_data_transformation"})
                clickhouse.copy_table(
                    "raw_data_remove_columns", "raw_data_null_data_transformation"
                )

            nd_na_query = r"""
                ALTER TABLE raw_data_null_data_transformation
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)(":\\s*)"(?:#?\\s*N\\s*/\\s*[DA]|#?\\s*N\\s*[DA])\\s*"',
                    '\\1"SEM INFORMACAO"'
                )
                WHERE match(
                    data_value,
                    '(?i)(":\\s*)"(?:#?\\s*N\\s*/\\s*[DA]|#?\\s*N\\s*[DA])\\s*"'
                )
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            logger.info("Executing ND/NA placeholders normalization")
            clickhouse.inject_sql(nd_na_query)

            logger.info("Executing special characters normalization")
            specials_query = r"""
                ALTER TABLE raw_data_null_data_transformation
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(:\\s*)"\\s*(?:-|--|\\.\\.|\\?|\\.)\\s*"(\\s*[,}])',
                    '\\1"SEM INFORMACAO"\\2'
                )
                WHERE match(
                    data_value,
                    '(:\\s*)"\\s*(?:-|--|\\.\\.|\\?|\\.)\\s*"(\\s*[,}])'
                )
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            clickhouse.inject_sql(specials_query)

            logger.info("Executing null values normalization")
            null_query = r"""
                ALTER TABLE raw_data_null_data_transformation
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(:\\s*)null(\\s*[,}])',
                    '\\1"SEM INFORMACAO"\\2'
                )
                WHERE match(
                    data_value,
                    '(:\\s*)null(\\s*[,}])'
                )
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            clickhouse.inject_sql(null_query)

            logger.info("Placeholders normalized to null successfully")
            return True

        except Exception as e:
            logger.error("Error executing invalid characters removal", {"error": str(e)})
            raise
