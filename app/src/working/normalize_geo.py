from infra import ClickHouseClient
from utils.logger.logger import logger


class NormalizeGeo:
    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting geo normalization process", {"incremental": incremental})
        
        try:
            if incremental:
                logger.info("Appending data for geo normalization", {"source": "raw_data_normalize_dates", "target": "raw_data_geo_normalized"})
                clickhouse.append_data_from_table(
                    "raw_data_normalize_dates", "raw_data_geo_normalized"
                )
            else:
                logger.info("Copying table for geo normalization", {"source": "raw_data_normalize_dates", "target": "raw_data_geo_normalized"})
                clickhouse.copy_table(
                    "raw_data_normalize_dates", "raw_data_geo_normalized"
                )

            convert_query = r"""
                ALTER TABLE raw_data_geo_normalized
                UPDATE data_value =
                    IF(
                        isValidJSON(data_value),
                        concat(
                            '{',
                            arrayStringConcat(
                                arrayMap(
                                    (k, v) ->
                                        concat(
                                            '"', k, '":',
                                            IF(
                                                k = 'latitude',
                                                IF(
                                                    isNull(toFloat64OrNull(replaceAll(v, '"', ''))),
                                                    'null',
                                                    toString(toInt64(round(toFloat64OrNull(replaceAll(v, '"', '')) * 1000000)))
                                                ),
                                                IF(
                                                    k = 'longitude',
                                                    IF(
                                                        isNull(toFloat64OrNull(replaceAll(v, '"', ''))),
                                                        'null',
                                                        toString(toInt64(round(toFloat64OrNull(replaceAll(v, '"', '')) * 1000000)))
                                                    ),
                                                    IF(
                                                        k = 'altitude',
                                                        IF(
                                                            isNull(toFloat64OrNull(replaceAll(v, '"', ''))),
                                                            'null',
                                                            toString(toInt64(round(toFloat64OrNull(replaceAll(v, '"', '')) * 1000000)))
                                                        ),
                                                        v
                                                    )
                                                )
                                            )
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
            logger.info("Executing geo coordinate conversion to microdegrees")
            clickhouse.inject_sql(convert_query)

            logger.info("Removing out-of-range geo coordinates")
            delete_out_of_range = r"""
                ALTER TABLE raw_data_geo_normalized
                DELETE WHERE
                    toInt64OrNull(JSONExtractRaw(data_value, 'latitude'))  <  -90000000 OR
                    toInt64OrNull(JSONExtractRaw(data_value, 'latitude'))  >   90000000 OR
                    toInt64OrNull(JSONExtractRaw(data_value, 'longitude')) < -180000000 OR
                    toInt64OrNull(JSONExtractRaw(data_value, 'longitude')) >  180000000 OR
                    toInt64OrNull(JSONExtractRaw(data_value, 'altitude'))  <  -430000000 OR
                    toInt64OrNull(JSONExtractRaw(data_value, 'altitude'))  >  8849000000
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            clickhouse.inject_sql(delete_out_of_range)

            logger.info("Geo normalization completed successfully (microdegrees conversion and range validation)")
            return True

        except Exception as e:
            logger.error("Error executing geo normalization", {"error": str(e)})
            raise
