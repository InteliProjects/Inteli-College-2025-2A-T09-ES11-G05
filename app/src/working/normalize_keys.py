from infra import ClickHouseClient
from utils.logger.logger import logger


class NormalizeKeys:
    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting key normalization process", {"incremental": incremental})
        
        try:
            if incremental:
                logger.info("Appending data for key normalization", {"source": "raw_data", "target": "raw_data_normalize_keys"})
                clickhouse.append_data_from_table("raw_data", "raw_data_normalize_keys")
            else:
                logger.info("Copying table for key normalization", {"source": "raw_data", "target": "raw_data_normalize_keys"})
                clickhouse.copy_table("raw_data", "raw_data_normalize_keys")

            query = r"""
                ALTER TABLE raw_data_normalize_keys
                UPDATE data_value =
                    IF(
                        isValidJSON(data_value),
                        concat(
                            '{',
                            arrayStringConcat(
                                arrayMap(
                                    (k, v) -> concat(
                                        '"',
                                        replaceRegexpAll(
                                            replaceRegexpAll(
                                                replaceRegexpAll(
                                                    replaceRegexpAll(
                                                        replaceRegexpAll(
                                                            replaceRegexpAll(
                                                                lower(k),
                                                                '[áàâãä]', 'a'
                                                            ),
                                                            '[éèêë]', 'e'
                                                        ),
                                                        '[íìîï]', 'i'
                                                    ),
                                                    '[óòôõö]', 'o'
                                                ),
                                                '[úùûü]', 'u'
                                            ),
                                            '[ç]', 'c'
                                        ),
                                        '":',
                                        v
                                    ),
                                    tupleElement(JSONExtractKeysAndValuesRaw(data_value), 1),
                                    tupleElement(JSONExtractKeysAndValuesRaw(data_value), 2)
                                ),
                                ','
                            ),
                            '}'
                        ),
                        data_value
                    )
                WHERE isValidJSON(data_value)
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            logger.info("Executing key normalization query")
            clickhouse.inject_sql(query)

            logger.info("Keys normalized successfully (lowercase + without accents)")
            return True

        except Exception as e:
            logger.error("Error executing key normalization", {"error": str(e)})
            raise
