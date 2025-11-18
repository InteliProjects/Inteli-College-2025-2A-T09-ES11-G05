from infra import ClickHouseClient
from working.normalize_dates import NormalizeDates
from working.removal_invalid_characters import RemovalOfInvalidCharacters
from working.remove_columns import RemoveColumns
from working.remove_invalid_properties import RemoveInvalidProperties
from working.normalize_keys import NormalizeKeys
from working.normalize_geo import NormalizeGeo
from working.remove_numeric_from_categorical import RemoveNumericFromCategorical
from working.normalize_enums import NormalizeEnums
from working.normalize_outliers import NormalizeOutliers
from utils.logger.logger import logger
from views import ViewsManager


class Pipeline:
    INTERMEDIATE_TABLES = [
        "raw_data_normalize_keys",
        "raw_data_remove_columns",
        "raw_data_null_data_transformation",
        "raw_data_valid_properties",
        "raw_data_normalize_dates",
        "raw_data_geo_normalized",
        "raw_data_categorical_transformation",
        "raw_data_enum_normalized",
        "raw_data_outliers_normalized",
        "qa_flags",
    ]

    @staticmethod
    def execute(mode="auto"):
        logger.info("Pipeline execution started", {"mode": mode})
        clickhouse = ClickHouseClient()

        try:
            if mode == "auto":
                mode = Pipeline._detect_pipeline_mode(clickhouse)

            if mode == "reset":
                logger.info("Executing pipeline in RESET mode (recreating tables)")
                Pipeline._execute_reset_mode(clickhouse)
            else:
                logger.info("Executing pipeline in INCREMENTAL mode (append)")
                Pipeline._execute_incremental_mode(clickhouse)

        finally:
            clickhouse.close()

    @staticmethod
    def _detect_pipeline_mode(clickhouse: ClickHouseClient):
        if not any(
            clickhouse.table_exists(table) for table in Pipeline.INTERMEDIATE_TABLES
        ):
            return "reset"

        if clickhouse.table_exists("raw_data"):
            return "append"

        return "reset"

    @staticmethod
    def _execute_reset_mode(clickhouse: ClickHouseClient):
        logger.info("Removing existing intermediate tables")
        clickhouse.drop_tables_if_exist(Pipeline.INTERMEDIATE_TABLES)

        Pipeline._execute_pipeline_steps(clickhouse, incremental=False)

    @staticmethod
    def _execute_incremental_mode(clickhouse: ClickHouseClient):
        Pipeline._execute_pipeline_steps(clickhouse, incremental=True)

    @staticmethod
    def _execute_pipeline_steps(
        clickhouse: ClickHouseClient, incremental: bool = False
    ):
        logger.info("Starting pipeline transformation steps", {"incremental": incremental})
        
        NormalizeKeys.execute(clickhouse, incremental=incremental)
        RemoveColumns.execute(clickhouse, incremental=incremental)
        RemovalOfInvalidCharacters.execute(clickhouse, incremental=incremental)
        RemoveInvalidProperties.execute(clickhouse, incremental=incremental)
        NormalizeDates.execute(clickhouse, incremental=incremental)
        NormalizeGeo.execute(clickhouse, incremental=incremental)
        RemoveNumericFromCategorical.execute(clickhouse, incremental=incremental)
        
        logger.info("Pipeline transformation steps completed successfully")
        Pipeline._create_dimensional_views()
        NormalizeEnums.execute(clickhouse, incremental=incremental)
        NormalizeOutliers.execute(
            clickhouse,
            incremental=incremental,
            zero_as_null_fields=[
                "custo_producao_reais_ha",
                "valor_medio_venda",
                "produtividade_final_sc_ha",
            ],
            impossible_zero_fields=[
                "espacamento_entre_linhas_cm",
                "populacao_almejadas_plantas_ha",
                "quantidade_sementes_kg_ha",
            ],
        )



    @staticmethod
    def _create_dimensional_views():
        try:
            success = ViewsManager.create_all_views()
            if success:
                logger.info("Dimension views created successfully!")
            else:
                logger.error("Error creating some dimension views. Check the logs for more details.")
        except Exception as e:
            logger.error(f"Error creating dimension views: {e}")

    @staticmethod
    def reset_all_tables():
        logger.info("Resetting all intermediate tables")
        clickhouse = ClickHouseClient()
        try:
            clickhouse.drop_tables_if_exist(Pipeline.INTERMEDIATE_TABLES)
            logger.info("All intermediate tables removed successfully")
        finally:
            clickhouse.close()


if __name__ == "__main__":
    Pipeline.execute()
