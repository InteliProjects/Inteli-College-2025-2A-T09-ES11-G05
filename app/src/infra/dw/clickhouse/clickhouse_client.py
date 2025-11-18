import clickhouse_connect
import logging
from .clickhouse_config import ClickHouseConfig
from utils import logger


class ClickHouseClient:
    def __init__(self):
        self._host = ClickHouseConfig.host
        self._port = ClickHouseConfig.port
        self._database = ClickHouseConfig.database
        self._username = ClickHouseConfig.username
        self._password = ClickHouseConfig.password
        self._client = self._get_client()

    def _get_client(self):
        return clickhouse_connect.get_client(
            host=self._host,
            port=self._port,
            database=self._database,
            username=self._username,
            password=self._password,
        )

    def inject_sql(self, sql: str):
        try:
            result = self._client.command(sql)
            return result
        except Exception:
            raise

    def copy_table(self, table_name: str, new_table_name: str):
        try:
            structure_query = f"DESCRIBE TABLE {table_name}"
            structure_result = self._client.query(structure_query)

            create_table_sql = f"CREATE TABLE {new_table_name} ("
            columns = []
            for row in structure_result.result_rows:
                column_name = row[0]
                column_type = row[1]
                columns.append(f"{column_name} {column_type}")

            create_table_sql += (
                ", ".join(columns) + ") ENGINE = MergeTree() ORDER BY tuple()"
            )
            self._client.command(create_table_sql)
            self._client.command(
                f"INSERT INTO {new_table_name} SELECT * FROM {table_name}"
            )

            logger.info(
                "Table copied successfully", {"from": table_name, "to": new_table_name}
            )
            return True
        except Exception as e:
            logger.error(
                "Error copying table",
                {"from": table_name, "to": new_table_name, "error": str(e)},
            )
            raise

    def get_table_count(self, table_name: str):
        try:
            result = self._client.query(f"SELECT COUNT(*) FROM {table_name}")
            return result.result_rows[0][0]
        except Exception as e:
            logging.error(f"Error getting table count: {e}")
            raise

    def table_exists(self, table_name: str):
        try:
            query = f"EXISTS TABLE {table_name}"
            result = self._client.query(query)
            return result.result_rows[0][0] == 1
        except Exception as e:
            logging.error(f"Error checking if table exists: {e}")
            return False

    def drop_tables_if_exist(self, table_names: list):
        try:
            for table_name in table_names:
                if self.table_exists(table_name):
                    self._client.command(f"DROP TABLE {table_name}")
                    logging.info(f"Table {table_name} dropped")
            return True
        except Exception as e:
            logging.error(f"Error dropping tables: {e}")
            raise

    def append_data_from_table(self, source_table: str, target_table: str):
        try:
            if not self.table_exists(target_table):
                self.copy_table(source_table, target_table)
            else:
                self._client.command(
                    f"INSERT INTO {target_table} SELECT * FROM {source_table}"
                )

            logging.info(f"Data appended from {source_table} to {target_table}")
            return True
        except Exception as e:
            logging.error(f"Error appending data: {e}")
            raise

    def close(self):
        if self._client:
            self._client.close()
            logger.info("Connection to ClickHouse closed")
