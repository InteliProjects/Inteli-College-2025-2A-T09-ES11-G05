import pandas as pd
from .schema import Schema, Tag, SCHEMAS
from utils import logger


class SchemaGenerator:
    @staticmethod
    def generate(df: pd.DataFrame) -> Schema:
        logger.info(
            "Generating schema from DataFrame", {"columns": df.columns.tolist()}
        )
        columns = set(df.columns)
        tag = SchemaGenerator._identify_tag(df)
        schema = Schema(columns, tag)
        logger.info(
            "Generated schema",
            {
                "extra": list(schema.extra),
                "tag": schema.tag.value if schema.tag else None,
                "is_valid": schema.is_valid,
                "missing": list(schema.missing),
                "grammatical_errors": list(schema.grammatical_errors),
            },
        )
        return schema

    @staticmethod
    def _identify_tag(df: pd.DataFrame) -> Tag | None:
        logger.info("Identifying tag for DataFrame", {"columns": df.columns.tolist()})
        THRESHOLD = 0.7
        actual_columns = set(df.columns)
        best_match = None
        best_ratio = 0

        for tag, schema in SCHEMAS.items():
            matching = len(schema & actual_columns)
            ratio = matching / len(schema)

            if ratio > best_ratio:
                best_ratio = ratio
                best_match = tag

        if best_ratio >= THRESHOLD:
            logger.info(
                "Identified tag for DataFrame",
                {
                    "tag": best_match.value if best_match else None,
                    "matching_ratio": best_ratio,
                },
            )
            return best_match

        logger.warning(
            "Could not identify tag for DataFrame",
            {"best_matching_ratio": best_ratio, "best_match": best_match},
        )
        return None
