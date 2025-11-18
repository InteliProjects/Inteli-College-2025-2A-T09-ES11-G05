from utils import SQLUtils


class InsertInRawData:
    @staticmethod
    def get(rows) -> str:
        values = ", ".join(
            f"({row['timestamp']}, '{row['data_tag']}', '{SQLUtils.escape(row['data_value'])}')"
            for row in rows
        )
        return f"INSERT INTO raw_data (timestamp, data_tag, data_value) VALUES {values}"
