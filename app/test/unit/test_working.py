import sys
import types
import os
import importlib.util
from unittest.mock import MagicMock, patch, call

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

fake_infra = types.ModuleType("infra")
fake_clickhouse = MagicMock(name="ClickHouseClient")
fake_infra.ClickHouseClient = fake_clickhouse

fake_utils = MagicMock()
fake_logger = MagicMock()

sys.modules["infra"] = fake_infra
sys.modules["infra.dl"] = types.ModuleType("infra.dl")
sys.modules["infra.dl.minio"] = types.ModuleType("infra.dl.minio")
sys.modules["infra.dl.minio.minio_config"] = types.ModuleType("infra.dl.minio.minio_config")
sys.modules["infra.dl.minio"].minio = MagicMock(name="minio")
sys.modules["utils"] = fake_utils
sys.modules["utils.logger"] = fake_logger

spec1 = importlib.util.spec_from_file_location(
    "normalize_dates", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'working', 'normalize_dates.py')
)
normalize_dates_module = importlib.util.module_from_spec(spec1)
spec1.loader.exec_module(normalize_dates_module)

spec2 = importlib.util.spec_from_file_location(
    "remove_columns", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'working', 'remove_columns.py')
)
remove_columns_module = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(remove_columns_module)

NormalizeDates = normalize_dates_module.NormalizeDates
RemoveColumns = remove_columns_module.RemoveColumns


class TestNormalizeDates:
    def setup_method(self):
        self.mock_client = MagicMock()

    def test_normalize_dates_execute_non_incremental(self):
        self.mock_client.copy_table.return_value = True
        self.mock_client.inject_sql.return_value = True
        
        result = NormalizeDates.execute(self.mock_client, incremental=False)
        
        assert result is True
        self.mock_client.copy_table.assert_called_once_with(
            "raw_data_valid_properties", "raw_data_normalize_dates"
        )
        assert self.mock_client.inject_sql.call_count == 8

    def test_normalize_dates_execute_incremental(self):
        self.mock_client.append_data_from_table.return_value = True
        self.mock_client.inject_sql.return_value = True
        
        result = NormalizeDates.execute(self.mock_client, incremental=True)
        
        assert result is True
        self.mock_client.append_data_from_table.assert_called_once_with(
            "raw_data_valid_properties", "raw_data_normalize_dates"
        )
        assert self.mock_client.inject_sql.call_count == 8

    def test_normalize_dates_sql_queries_format(self):
        self.mock_client.inject_sql.return_value = True
        
        NormalizeDates.execute(self.mock_client)
        
        calls = self.mock_client.inject_sql.call_args_list
        assert len(calls) == 8
        
        for call_args in calls:
            sql_query = call_args[0][0]
            assert "ALTER TABLE raw_data_normalize_dates" in sql_query
            assert "UPDATE data_value" in sql_query
            assert "replaceRegexpAll" in sql_query

    def test_normalize_dates_date_keys_constant(self):
        expected_keys = [
            "data_nascimento_produtor",
            "data_nascimento_consultor", 
            "data_semeadura",
            "data_ultima_edicao"
        ]
        assert NormalizeDates.DATE_KEYS == expected_keys


class TestRemoveColumns:
    def setup_method(self):
        self.mock_client = MagicMock()

    def test_remove_columns_execute_non_incremental(self):
        self.mock_client.copy_table.return_value = True
        self.mock_client.inject_sql.return_value = True
        
        result = RemoveColumns.execute(self.mock_client, incremental=False)
        
        assert result is True
        self.mock_client.copy_table.assert_called_once_with(
            "raw_data_normalize_keys", "raw_data_remove_columns"
        )
        self.mock_client.inject_sql.assert_called_once()

    def test_remove_columns_execute_incremental(self):
        self.mock_client.append_data_from_table.return_value = True
        self.mock_client.inject_sql.return_value = True
        
        result = RemoveColumns.execute(self.mock_client, incremental=True)
        
        assert result is True
        self.mock_client.append_data_from_table.assert_called_once_with(
            "raw_data_normalize_keys", "raw_data_remove_columns"
        )
        self.mock_client.inject_sql.assert_called_once()

    def test_remove_columns_sql_query_format(self):
        self.mock_client.inject_sql.return_value = True
        
        RemoveColumns.execute(self.mock_client)
        
        call_args = self.mock_client.inject_sql.call_args
        sql_query = call_args[0][0]
        
        assert "ALTER TABLE raw_data_remove_columns" in sql_query
        assert "UPDATE data_value" in sql_query
        assert "JSONExtractKeysAndValuesRaw" in sql_query
        assert "isValidJSON" in sql_query

    def test_remove_columns_drop_keys_in_query(self):
        self.mock_client.inject_sql.return_value = True
        
        RemoveColumns.execute(self.mock_client)
        
        call_args = self.mock_client.inject_sql.call_args
        sql_query = call_args[0][0]
        
        for key in RemoveColumns.DROP_KEYS[:5]:
            assert f"'{key}'" in sql_query

    def test_remove_columns_drop_keys_constant(self):
        assert isinstance(RemoveColumns.DROP_KEYS, list)
        assert len(RemoveColumns.DROP_KEYS) > 0
        
        expected_keys = [
            "cpf_cnpj_produtor",
            "email_produtor", 
            "fone1_produtor"
        ]
        for key in expected_keys:
            assert key in RemoveColumns.DROP_KEYS


class TestWorkingModulesIntegration:
    def test_both_modules_have_consistent_interface(self):
        assert hasattr(NormalizeDates, 'execute')
        assert hasattr(RemoveColumns, 'execute')
        
        assert callable(NormalizeDates.execute)
        assert callable(RemoveColumns.execute)

    def test_modules_can_be_chained(self):
        mock_client = MagicMock()
        mock_client.copy_table.return_value = True
        mock_client.append_data_from_table.return_value = True
        mock_client.inject_sql.return_value = True
        
        result1 = NormalizeDates.execute(mock_client)
        result2 = RemoveColumns.execute(mock_client)
        
        assert result1 is True
        assert result2 is True
