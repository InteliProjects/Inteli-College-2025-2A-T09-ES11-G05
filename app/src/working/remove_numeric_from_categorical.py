from infra import ClickHouseClient
from utils.logger.logger import logger


class RemoveNumericFromCategorical:
    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting categorical transformation - removing numeric values", {"incremental": incremental})
        
        try:
            if incremental:
                logger.info("Appending data for categorical transformation", {"source": "raw_data_geo_normalized", "target": "raw_data_categorical_transformation"})
                clickhouse.append_data_from_table(
                    "raw_data_geo_normalized", "raw_data_categorical_transformation"
                )
            else:
                logger.info("Copying table for categorical transformation", {"source": "raw_data_geo_normalized", "target": "raw_data_categorical_transformation"})
                clickhouse.copy_table(
                    "raw_data_geo_normalized", "raw_data_categorical_transformation"
                )

            categorical_columns = [
                "safrinha",
                "arranjo_espacial",
                "fabricante_produto",
                "produto",
            ]

            for column in categorical_columns:
                numeric_removal_query = f"""
                    ALTER TABLE raw_data_categorical_transformation
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '("{column}"\\s*:\\s*)"?\\s*\\d+\\.?\\d*\\s*"?(\\s*[,}}])',
                        '\\\\1"SEM INFORMACAO"\\\\2'
                    )
                    WHERE match(
                        data_value,
                        '("{column}"\\s*:\\s*)"?\\s*\\d+\\.?\\d*\\s*"?(\\s*[,}}])'
                    )
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """
                clickhouse.inject_sql(numeric_removal_query)
                logger.info("Numeric values removed from categorical column", {"column": column})

            general_numeric_query = r"""
                ALTER TABLE raw_data_categorical_transformation
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '("(?:safrinha|categoria|procedencia_semente|fatores_importancia_na_escolha_do_cultivar|realizou_dessecacao|estadio_dessecacao|produto_utilizado_dessecacao|situacao_inscricao|auditoria_realizada|classificado|status_classificacao|ciclo_maturacao_cultivar)"\\s*:\\s*)(?:"?\\s*\\d+\\.?\\d*\\s*"?)(\\s*[,}])',
                    '\\1"SEM INFORMACAO"\\2'
                )
                WHERE match(
                    data_value,
                    '("(?:safrinha|categoria|procedencia_semente|fatores_importancia_na_escolha_do_cultivar|realizou_dessecacao|estadio_dessecacao|produto_utilizado_dessecacao|situacao_inscricao|auditoria_realizada|classificado|status_classificacao|ciclo_maturacao_cultivar)"\\s*:\\s*)(?:"?\\s*\\d+\\.?\\d*\\s*"?)(\\s*[,}])'
                )
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            clickhouse.inject_sql(general_numeric_query)
            logger.info("General numeric removal query executed")

            logger.info("Categorical transformation completed successfully")
            return True

        except Exception as e:
            logger.error("Error executing categorical transformation", {"error": str(e)})
            raise
