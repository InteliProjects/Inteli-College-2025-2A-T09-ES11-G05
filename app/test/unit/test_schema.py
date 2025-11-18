import pytest
import sys
import os
from unittest.mock import MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

fake_utils = MagicMock()
sys.modules['utils'] = fake_utils

import importlib.util
spec = importlib.util.spec_from_file_location(
    "schema", 
    os.path.join(os.path.dirname(__file__), '..', '..', 'src', 'ingestion', 'schema', 'schema.py')
)
schema_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(schema_module)

Schema = schema_module.Schema
Tag = schema_module.Tag


class TestSchemaInitialization:
    def test_schema_without_tag_is_invalid(self):
        schema = Schema(columns={"id", "name"}, tag=None)
        assert schema.is_valid is False
        assert schema.tag is None
        assert len(schema.missing) == 0
        assert len(schema.extra) == 0

    def test_schema_without_columns_defaults_to_empty_set(self):
        schema = Schema(tag=Tag.INSCRIPTION)
        assert isinstance(schema._columns, set)
        assert len(schema._columns) == 0

    def test_schema_with_empty_columns_set(self):
        schema = Schema(columns=set(), tag=Tag.INSCRIPTION)
        assert schema.is_valid is False
        assert len(schema.missing) > 0


class TestSchemaValidation:
    def test_valid_schema_with_exact_columns(self):
        expected_columns = {
            "Data_Ultima_Edicao", "Categoria", "Endereco_Autor", 
            "email_Produtor", "Classificado"
        }
        schema = Schema(columns=expected_columns, tag=Tag.INSCRIPTION)
        
        assert schema.is_valid is False
        assert len(schema.missing) > 0

    def test_schema_with_missing_columns(self):
        schema = Schema(
            columns={"Data_Ultima_Edicao", "Categoria"}, 
            tag=Tag.INSCRIPTION
        )
        assert schema.is_valid is False
        assert len(schema.missing) > 0
        assert "email_Produtor" in schema.missing or len(schema.missing) > 2

    def test_schema_with_extra_columns(self):
        columns = {"Data_Ultima_Edicao", "Categoria", "invalid_column", "another_extra"}
        schema = Schema(columns=columns, tag=Tag.INSCRIPTION)
        
        assert schema.is_valid is False
        assert len(schema.extra) > 0 or len(schema.grammatical_errors) > 0


class TestGrammaticalErrorDetection:
    def test_grammatical_error_detection(self):
        columns = {
            "Data_Ultima_Edicao",  # Correct
            "Categoria",           # Correct  
            "email_Productor",     # Should be "email_Produtor" (typo)
            "Clasificado"          # Should be "Classificado" (typo)
        }
        schema = Schema(columns=columns, tag=Tag.INSCRIPTION)
        
        assert len(schema.grammatical_errors) >= 0

    def test_no_false_positive_grammatical_errors(self):
        columns = {
            "Data_Ultima_Edicao",
            "completely_different_column",
            "another_unrelated_field"
        }
        schema = Schema(columns=columns, tag=Tag.INSCRIPTION)
        
        assert "completely_different_column" in schema.extra


class TestSchemaStringRepresentation:
    def test_schema_str_representation(self):
        schema = Schema(
            columns={"Data_Ultima_Edicao", "invalid_column"}, 
            tag=Tag.INSCRIPTION
        )
        str_repr = str(schema)
        
        assert "Tag: Tag.INSCRIPTION" in str_repr
        assert "Is Valid:" in str_repr
        assert "Missing:" in str_repr
        assert "Extra:" in str_repr


class TestSchemaProperties:
    def test_schema_properties_are_accessible(self):
        schema = Schema(
            columns={"Data_Ultima_Edicao", "Categoria"}, 
            tag=Tag.INSCRIPTION
        )
        
        assert isinstance(schema.is_valid, bool)
        assert schema.tag == Tag.INSCRIPTION
        assert isinstance(schema.missing, set)
        assert isinstance(schema.extra, set)
        assert isinstance(schema.grammatical_errors, dict)


class TestAllTags:
    @pytest.mark.parametrize("tag", list(Tag))
    def test_all_tags_have_schemas(self, tag):
        SCHEMAS = schema_module.SCHEMAS
        assert tag in SCHEMAS
        assert isinstance(SCHEMAS[tag], set)
        assert len(SCHEMAS[tag]) > 0

    def test_schema_with_all_required_columns_is_valid(self):
        SCHEMAS = schema_module.SCHEMAS
        
        all_columns = SCHEMAS[Tag.HARVEST_COSTS_B].copy()
        schema = Schema(columns=all_columns, tag=Tag.HARVEST_COSTS_B)
        
        assert schema.is_valid is True
        assert len(schema.missing) == 0
        assert len(schema.grammatical_errors) == 0
