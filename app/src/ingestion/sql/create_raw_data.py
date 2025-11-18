class CreateRawData:
    @staticmethod
    def get() -> str:
        return """
            CREATE TABLE IF NOT EXISTS raw_data (
                timestamp UInt32,
                data_value String,
                data_tag String
            ) ENGINE = ReplacingMergeTree()
            PRIMARY KEY (timestamp, data_tag, data_value)
            ORDER BY (timestamp, data_tag, data_value);
        """
