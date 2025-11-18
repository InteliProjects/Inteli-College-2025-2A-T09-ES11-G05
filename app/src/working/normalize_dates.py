from infra import ClickHouseClient
from utils import logger


class NormalizeDates:
    DATE_KEYS = [
        "data_nascimento_produtor",
        "data_nascimento_consultor",
        "data_semeadura",
        "data_ultima_edicao",
    ]

    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting date normalization process", {"incremental": incremental, "date_keys": len(NormalizeDates.DATE_KEYS)})
        
        try:
            if incremental:
                logger.info("Appending data for date normalization", {"source": "raw_data_valid_properties", "target": "raw_data_normalize_dates"})
                clickhouse.append_data_from_table(
                    "raw_data_valid_properties", "raw_data_normalize_dates"
                )
            else:
                logger.info("Copying table for date normalization", {"source": "raw_data_valid_properties", "target": "raw_data_normalize_dates"})
                clickhouse.copy_table(
                    "raw_data_valid_properties", "raw_data_normalize_dates"
                )

            logger.info("Executing date normalization queries")
            for key in NormalizeDates.DATE_KEYS:
                logger.info("Normalizing date format for key", {"key": key})
                q1 = rf"""
                    ALTER TABLE raw_data_normalize_dates
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '("{key}"\\s*:\\s*")([0-9]{{4}})[/\\.-]([0-9]{{2}})[/\\.-]([0-9]{{2}})("\\s*[,}}])',
                        '\\1\\2-\\3-\\4\\5'
                    )
                    WHERE match(
                        data_value,
                        '("{key}"\\s*:\\s*")([0-9]{{4}})[/\\.-]([0-9]{{2}})[/\\.-]([0-9]{{2}})("\\s*[,}}])'
                    )
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """
                clickhouse.inject_sql(q1)

                q2 = rf"""
                    ALTER TABLE raw_data_normalize_dates
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '("{key}"\\s*:\\s*")([0-9]{{2}})[/\\.-]([0-9]{{2}})[/\\.-]([0-9]{{4}})("\\s*[,}}])',
                        '\\1\\4-\\3-\\2\\5'
                    )
                    WHERE match(
                        data_value,
                        '("{key}"\\s*:\\s*")([0-9]{{2}})[/\\.-]([0-9]{{2}})[/\\.-]([0-9]{{4}})("\\s*[,}}])'
                    )
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """
                clickhouse.inject_sql(q2)

            logger.info("Dates normalized to YYYY-MM-DD successfully")
            return True

        except Exception as e:
            logger.error("Error executing date normalization", {"error": str(e)})
            raise
