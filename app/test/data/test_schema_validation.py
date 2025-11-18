import pytest
from app.src.ingestion.schema.schema import Schema
from app.src.ingestion.schema import Tag


def test_schema_missing_and_extra():

    columns = {"id", "nome"}
    schema = Schema(columns=columns, tag=Tag.AGRICULTURAL_IMPLEMENTATION)
    assert "Nome_Consultor" in schema.missing
    assert "nome" in schema.extra

    assert isinstance(schema.grammatical_errors, dict)
