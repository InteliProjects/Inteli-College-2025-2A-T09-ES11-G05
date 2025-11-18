from infra import ClickHouseClient
from utils import logger


class RemoveInvalidProperties:
    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting invalid properties removal process", {"incremental": incremental})
        
        try:
            if incremental:
                logger.info("Appending data for invalid properties removal", {"source": "raw_data_null_data_transformation", "target": "raw_data_valid_properties"})
                clickhouse.append_data_from_table(
                    "raw_data_null_data_transformation", "raw_data_valid_properties"
                )
            else:
                logger.info("Copying table for invalid properties removal", {"source": "raw_data_null_data_transformation", "target": "raw_data_valid_properties"})
                clickhouse.copy_table(
                    "raw_data_null_data_transformation", "raw_data_valid_properties"
                )

            query = r"""
                ALTER TABLE raw_data_valid_properties
                DELETE WHERE
                    lower(JSONExtractString(data_value, 'auditoria_realizada')) = 'nao'
                    OR toFloat64OrNull(JSONExtractRaw(data_value, 'tamanho_propriedade')) <= 0
                    OR toFloat64OrNull(JSONExtractRaw(data_value, 'total_area_cultivada_soja_propriedade')) <= 0
                    OR toFloat64OrNull(JSONExtractRaw(data_value, 'area_agricultavel_propriedade')) <= 0
                    OR toFloat64OrNull(JSONExtractRaw(data_value, 'area_cultivada_soja_propriedade')) <= 0
                    OR (
                        toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_final_sc_ha')) = 0
                        OR toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_final_sc_ha')) < 50
                        OR toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_final_sc_ha')) > 149.09
                    )
                    OR toFloat64OrNull(JSONExtractRaw(data_value, 'numero_linhas')) <= 0
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            logger.info("Executing invalid properties removal query")
            clickhouse.inject_sql(query)

            logger.info("Invalid records removed successfully")
            return True

        except Exception as e:
            logger.error("Error executing invalid properties removal", {"error": str(e)})
            raise
