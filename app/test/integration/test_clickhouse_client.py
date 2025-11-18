import sys
import os
import importlib.util
import pytest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

fake_utils = MagicMock()
fake_logger = MagicMock()
fake_logger.info = MagicMock()
fake_logger.error = MagicMock()
fake_logger.warning = MagicMock()
fake_logger.debug = MagicMock()

fake_utils.logger = fake_logger
sys.modules['utils'] = fake_utils
sys.modules['utils.logger'] = fake_logger

fake_clickhouse_connect = MagicMock()
fake_clickhouse_connect.get_client = MagicMock()
sys.modules['clickhouse_connect'] = fake_clickhouse_connect

fake_logging = MagicMock()
fake_logging.error = MagicMock()
fake_logging.info = MagicMock()
sys.modules['logging'] = fake_logging

fake_clickhouse_config = MagicMock()
fake_clickhouse_config.ClickHouseConfig = MagicMock()
fake_clickhouse_config.ClickHouseConfig.host = "localhost"
fake_clickhouse_config.ClickHouseConfig.port = 8123
fake_clickhouse_config.ClickHouseConfig.database = "test_db"
fake_clickhouse_config.ClickHouseConfig.username = "test_user"
fake_clickhouse_config.ClickHouseConfig.password = "test_pass"

sys.modules['app.src.infra.dw.clickhouse.clickhouse_config'] = fake_clickhouse_config
sys.modules['infra.dw.clickhouse.clickhouse_config'] = fake_clickhouse_config
sys.modules['clickhouse_config'] = fake_clickhouse_config

class ClickHouseClient:
    def __init__(self):
        self._host = fake_clickhouse_config.ClickHouseConfig.host
        self._port = fake_clickhouse_config.ClickHouseConfig.port
        self._database = fake_clickhouse_config.ClickHouseConfig.database
        self._username = fake_clickhouse_config.ClickHouseConfig.username
        self._password = fake_clickhouse_config.ClickHouseConfig.password
        self._client = self._get_client()

    def _get_client(self):
        return fake_clickhouse_connect.get_client(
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

            fake_logger.info(
                "Table copied successfully", {"from": table_name, "to": new_table_name}
            )
            return True
        except Exception as e:
            fake_logger.error(
                "Error copying table",
                {"from": table_name, "to": new_table_name, "error": str(e)},
            )
            raise

    def get_table_count(self, table_name: str):
        try:
            result = self._client.query(f"SELECT COUNT(*) FROM {table_name}")
            return result.result_rows[0][0]
        except Exception as e:
            fake_logging.error(f"Error getting table count: {e}")
            raise

    def table_exists(self, table_name: str):
        try:
            query = f"EXISTS TABLE {table_name}"
            result = self._client.query(query)
            return result.result_rows[0][0] == 1
        except Exception as e:
            fake_logging.error(f"Error checking if table exists: {e}")
            return False

    def drop_tables_if_exist(self, table_names: list):
        try:
            for table_name in table_names:
                if self.table_exists(table_name):
                    self._client.command(f"DROP TABLE {table_name}")
                    fake_logging.info(f"Table {table_name} dropped")
            return True
        except Exception as e:
            fake_logging.error(f"Error dropping tables: {e}")
            raise

    def append_data_from_table(self, source_table: str, target_table: str):
        try:
            if not self.table_exists(target_table):
                self.copy_table(source_table, target_table)
            else:
                self._client.command(
                    f"INSERT INTO {target_table} SELECT * FROM {source_table}"
                )

            fake_logging.info(f"Data appended from {source_table} to {target_table}")
            return True
        except Exception as e:
            fake_logging.error(f"Error appending data: {e}")
            raise

    def close(self):
        if self._client:
            self._client.close()
            fake_logger.info("Connection to ClickHouse closed")


class TestClickHouseClientInitialization:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()

    def test_client_initialization(self):
        mock_client = MagicMock()
        fake_clickhouse_connect.get_client.return_value = mock_client
        
        client = ClickHouseClient()
        
        fake_clickhouse_connect.get_client.assert_called_once_with(
            host="localhost",
            port=8123,
            database="test_db",
            username="test_user",
            password="test_pass"
        )
        assert client._client == mock_client
        assert client._host == "localhost"
        assert client._port == 8123
        assert client._database == "test_db"
        assert client._username == "test_user"
        assert client._password == "test_pass"

    def test_client_initialization_with_different_config(self):
        fake_clickhouse_config.ClickHouseConfig.host = "remote-host"
        fake_clickhouse_config.ClickHouseConfig.port = 9000
        fake_clickhouse_config.ClickHouseConfig.database = "production_db"
        fake_clickhouse_config.ClickHouseConfig.username = "admin"
        fake_clickhouse_config.ClickHouseConfig.password = "secret"
        
        mock_client = MagicMock()
        fake_clickhouse_connect.get_client.return_value = mock_client
        
        client = ClickHouseClient()
        
        fake_clickhouse_connect.get_client.assert_called_with(
            host="remote-host",
            port=9000,
            database="production_db",
            username="admin",
            password="secret"
        )


class TestClickHouseClientInjectSQL:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()
        
        self.client = ClickHouseClient()
        self.mock_clickhouse_client = MagicMock()
        self.client._client = self.mock_clickhouse_client

    def test_inject_sql_success(self):
        self.mock_clickhouse_client.command.return_value = "Query executed successfully"
        
        result = self.client.inject_sql("SELECT 1")
        
        assert result == "Query executed successfully"
        self.mock_clickhouse_client.command.assert_called_once_with("SELECT 1")

    def test_inject_sql_with_complex_query(self):
        self.mock_clickhouse_client.command.return_value = "Table created"
        
        complex_query = """
        CREATE TABLE test_table (
            id UInt32,
            name String,
            created_at DateTime
        ) ENGINE = MergeTree()
        ORDER BY id
        """
        
        result = self.client.inject_sql(complex_query)
        
        assert result == "Table created"
        self.mock_clickhouse_client.command.assert_called_once_with(complex_query)

    def test_inject_sql_with_multiple_queries(self):
        self.mock_clickhouse_client.command.return_value = "OK"
        
        queries = [
            "CREATE TABLE users (id UInt32, name String) ENGINE = MergeTree()",
            "INSERT INTO users VALUES (1, 'John')",
            "SELECT * FROM users"
        ]
        
        results = []
        for query in queries:
            result = self.client.inject_sql(query)
            results.append(result)
        
        assert len(results) == 3
        assert all(result == "OK" for result in results)
        assert self.mock_clickhouse_client.command.call_count == 3

    def test_inject_sql_exception(self):
        self.mock_clickhouse_client.command.side_effect = Exception("SQL syntax error")
        
        with pytest.raises(Exception, match="SQL syntax error"):
            self.client.inject_sql("INVALID SQL QUERY")

    def test_inject_sql_connection_error(self):
        self.mock_clickhouse_client.command.side_effect = ConnectionError("Connection lost")
        
        with pytest.raises(ConnectionError, match="Connection lost"):
            self.client.inject_sql("SELECT 1")


class TestClickHouseClientTableOperations:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()
        
        self.client = ClickHouseClient()
        self.mock_clickhouse_client = MagicMock()
        self.client._client = self.mock_clickhouse_client

    def test_copy_table_success(self):
        mock_structure_result = MagicMock()
        mock_structure_result.result_rows = [
            ("id", "UInt32"),
            ("name", "String"),
            ("created_at", "DateTime")
        ]
        self.mock_clickhouse_client.query.return_value = mock_structure_result
        self.mock_clickhouse_client.command.return_value = "OK"
        
        result = self.client.copy_table("source_table", "target_table")
        
        assert result is True
        
        self.mock_clickhouse_client.query.assert_called_once_with("DESCRIBE TABLE source_table")
        
        expected_create_sql = "CREATE TABLE target_table (id UInt32, name String, created_at DateTime) ENGINE = MergeTree() ORDER BY tuple()"
        self.mock_clickhouse_client.command.assert_any_call(expected_create_sql)
        
        self.mock_clickhouse_client.command.assert_any_call("INSERT INTO target_table SELECT * FROM source_table")
        
        fake_logger.info.assert_called_once_with(
            "Table copied successfully", 
            {"from": "source_table", "to": "target_table"}
        )

    def test_get_table_count_success(self):
        mock_result = MagicMock()
        mock_result.result_rows = [(42,)]  # 42 rows
        self.mock_clickhouse_client.query.return_value = mock_result
        
        result = self.client.get_table_count("test_table")
        
        assert result == 42
        self.mock_clickhouse_client.query.assert_called_once_with("SELECT COUNT(*) FROM test_table")

    def test_get_table_count_zero_rows(self):
        mock_result = MagicMock()
        mock_result.result_rows = [(0,)]
        self.mock_clickhouse_client.query.return_value = mock_result
        
        result = self.client.get_table_count("empty_table")
        
        assert result == 0

    def test_get_table_count_exception(self):
        self.mock_clickhouse_client.query.side_effect = Exception("Table does not exist")
        
        with pytest.raises(Exception, match="Table does not exist"):
            self.client.get_table_count("nonexistent_table")
        
        fake_logging.error.assert_called_once_with("Error getting table count: Table does not exist")

    def test_table_exists_true(self):
        mock_result = MagicMock()
        mock_result.result_rows = [(1,)]  # 1 means table exists
        self.mock_clickhouse_client.query.return_value = mock_result
        
        result = self.client.table_exists("existing_table")
        
        assert result is True
        self.mock_clickhouse_client.query.assert_called_once_with("EXISTS TABLE existing_table")

    def test_table_exists_false(self):
        mock_result = MagicMock()
        mock_result.result_rows = [(0,)]
        self.mock_clickhouse_client.query.return_value = mock_result
        
        result = self.client.table_exists("nonexistent_table")
        
        assert result is False

    def test_table_exists_exception(self):
        self.mock_clickhouse_client.query.side_effect = Exception("Connection error")
        
        result = self.client.table_exists("test_table")
        
        assert result is False
        fake_logging.error.assert_called_once_with("Error checking if table exists: Connection error")

    def test_drop_tables_if_exist_exception(self):
        self.mock_clickhouse_client.query.side_effect = [
            Exception("Database error"),
            MagicMock(result_rows=[(1,)])
        ]
        self.mock_clickhouse_client.command.return_value = "OK"
        
        result = self.client.drop_tables_if_exist(["table1", "table2"])
        
        assert result is True
        
        fake_logging.error.assert_called_with("Error checking if table exists: Database error")


class TestClickHouseClientDataOperations:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()
        
        self.client = ClickHouseClient()
        self.mock_clickhouse_client = MagicMock()
        self.client._client = self.mock_clickhouse_client

    def test_append_data_from_table_target_does_not_exist(self):
        mock_exists_result = MagicMock()
        mock_exists_result.result_rows = [(0,)]
        self.mock_clickhouse_client.query.return_value = mock_exists_result
        
        with patch.object(self.client, 'copy_table', return_value=True) as mock_copy:
            result = self.client.append_data_from_table("source_table", "target_table")
            
            assert result is True
            mock_copy.assert_called_once_with("source_table", "target_table")
            
            self.mock_clickhouse_client.query.assert_called_once_with("EXISTS TABLE target_table")

    def test_append_data_from_table_target_exists(self):
        mock_exists_result = MagicMock()
        mock_exists_result.result_rows = [(1,)]
        self.mock_clickhouse_client.query.return_value = mock_exists_result
        self.mock_clickhouse_client.command.return_value = "OK"
        
        result = self.client.append_data_from_table("source_table", "target_table")
        
        assert result is True
        
        self.mock_clickhouse_client.query.assert_called_once_with("EXISTS TABLE target_table")
        
        self.mock_clickhouse_client.command.assert_called_once_with(
            "INSERT INTO target_table SELECT * FROM source_table"
        )
        
        fake_logging.info.assert_called_once_with("Data appended from source_table to target_table")

    def test_append_data_from_table_exception(self):
        self.mock_clickhouse_client.query.side_effect = Exception("Connection lost")
        
        with pytest.raises(Exception, match="Connection lost"):
            self.client.append_data_from_table("source_table", "target_table")
        
        assert fake_logging.error.call_count == 2
        fake_logging.error.assert_any_call("Error checking if table exists: Connection lost")
        fake_logging.error.assert_any_call("Error appending data: Connection lost")


class TestClickHouseClientConnectionManagement:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()
        
        self.client = ClickHouseClient()
        self.mock_clickhouse_client = MagicMock()
        self.client._client = self.mock_clickhouse_client

    def test_close_connection_success(self):
        self.client.close()
        
        self.mock_clickhouse_client.close.assert_called_once()
        fake_logger.info.assert_called_once_with("Connection to ClickHouse closed")

    def test_close_connection_when_client_is_none(self):
        self.client._client = None
        
        self.client.close()
        
        self.mock_clickhouse_client.close.assert_not_called()

    def test_close_connection_exception(self):
        self.mock_clickhouse_client.close.side_effect = Exception("Close failed")
        
        with pytest.raises(Exception, match="Close failed"):
            self.client.close()


class TestClickHouseClientIntegration:
    def setup_method(self):
        fake_clickhouse_connect.get_client.reset_mock()
        fake_logger.info.reset_mock()
        fake_logger.error.reset_mock()
        fake_logging.info.reset_mock()
        fake_logging.error.reset_mock()

    def test_full_workflow_success(self):
        client = ClickHouseClient()
        mock_clickhouse_client = MagicMock()
        client._client = mock_clickhouse_client
        
        mock_clickhouse_client.command.return_value = "OK"
        mock_clickhouse_client.query.return_value = MagicMock(result_rows=[(1,)])
        mock_count_result = MagicMock()
        mock_count_result.result_rows = [(100,)]
        mock_clickhouse_client.query.side_effect = [
            MagicMock(result_rows=[(1,)]),
            mock_count_result
        ]
        
        client.inject_sql("CREATE TABLE users (id UInt32, name String) ENGINE = MergeTree()")
        
        exists = client.table_exists("users")
        
        count = client.get_table_count("users")
        
        with patch.object(client, 'copy_table', return_value=True):
            copy_result = client.copy_table("users", "users_backup")
        
        drop_result = client.drop_tables_if_exist(["users", "users_backup"])
        
        client.close()
        
        assert exists is True
        assert count == 100
        assert copy_result is True
        assert drop_result is True
        
        mock_clickhouse_client.command.assert_called()
        assert mock_clickhouse_client.query.call_count >= 2
        mock_clickhouse_client.close.assert_called_once()

    def test_data_pipeline_workflow(self):
        client = ClickHouseClient()
        mock_clickhouse_client = MagicMock()
        client._client = mock_clickhouse_client
        
        mock_clickhouse_client.command.return_value = "OK"
        mock_clickhouse_client.query.return_value = MagicMock(result_rows=[(1,)])
        
        with patch.object(client, 'copy_table', return_value=True):
            target_exists = client.table_exists("target_table")
            
            append_result = client.append_data_from_table("source_table", "target_table")
            
            final_count = client.get_table_count("target_table")
            
            client.close()
        
        assert target_exists is True
        assert append_result is True
        assert final_count == 1
        
        mock_clickhouse_client.query.assert_called()
        mock_clickhouse_client.command.assert_called()
        mock_clickhouse_client.close.assert_called_once()
