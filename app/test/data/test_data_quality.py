import pytest
from unittest.mock import MagicMock
from app.src.working.removal_invalid_characters import RemovalOfInvalidCharacters


def test_removal_of_invalid_chars():
    mock_clickhouse = MagicMock()
    mock_clickhouse.copy_table.return_value = None
    mock_clickhouse.inject_sql.return_value = None

    result = RemovalOfInvalidCharacters.execute(mock_clickhouse)

    assert result is True
    mock_clickhouse.copy_table.assert_called_once_with(
        "raw_data_remove_columns", "raw_data_null_data_transformation"
    )
    assert mock_clickhouse.inject_sql.call_count == 3
