from utils import logger
from infra import ClickHouseClient


class NormalizeEnums:

    @staticmethod
    def _run_mutations(clickhouse: ClickHouseClient, queries: list[str]) -> None:
        for i, q in enumerate(queries, 1):
            logger.info(f"[NormalizeEnums] Executando mutação {i}/{len(queries)}")
            clickhouse.inject_sql(q)

    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Iniciando normalize_enums...")
        try:
            if incremental:
                clickhouse.append_data_from_table(
                    "raw_data_categorical_transformation",
                    "raw_data_enum_normalized",
                )
                logger.info(
                    "NormalizeEnums: modo INCREMENTAL (append) aplicado na tabela raw_data_enum_normalized."
                )
            else:
                clickhouse.copy_table(
                    "raw_data_categorical_transformation",
                    "raw_data_enum_normalized",
                )
                logger.info(
                    "NormalizeEnums: modo RESET (copy) aplicado na tabela raw_data_enum_normalized."
                )

            mutations: list[str] = []

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Categoria"\s*:\s*"\s*irrigada\s*"',
                    '"Categoria":"IRRIGADA"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Categoria"\s*:\s*"\s*irrigada\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Categoria"\s*:\s*"\s*n(?:a|ã)o[_\s-]?irrigada\s*"',
                    '"Categoria":"NAO_IRRIGADA"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Categoria"\s*:\s*"\s*n(?:a|ã)o[_\s-]?irrigada\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Tipo_Irrigacao_Area_Inscrita"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Tipo_Irrigacao_Area_Inscrita":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Tipo_Irrigacao_Area_Inscrita"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Safrinha"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Safrinha":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Safrinha"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Fabricante_Cultivar"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Fabricante_Cultivar":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Fabricante_Cultivar"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Utilizou_Refugio"\s*:\s*"\s*sim\s*"',
                    '"Utilizou_Refugio":"SIM"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Utilizou_Refugio"\s*:\s*"\s*sim\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Utilizou_Refugio"\s*:\s*"\s*n(?:a|ã)o\s*"',
                    '"Utilizou_Refugio":"NAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Utilizou_Refugio"\s*:\s*"\s*n(?:a|ã)o\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Cultivar_Refugio"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Cultivar_Refugio":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Cultivar_Refugio"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Arranjo_Espacial"\s*:\s*"(?:192\.00|192\.000)"',
                    '"Arranjo_Espacial":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Arranjo_Espacial"\s*:\s*"(?:192\.00|192\.000)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Produto"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Produto":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Produto"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Estadio_Fenologico"\s*:\s*"\s*n(?:a|ã)o\s+sei\s*"',
                    '"Estadio_Fenologico":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Estadio_Fenologico"\s*:\s*"\s*n(?:a|ã)o\s+sei\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Forma_Aplicacao"\s*:\s*"\s*a(?:é|e)re[ao]\s*"',
                    '"Forma_Aplicacao":"AEREA"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Forma_Aplicacao"\s*:\s*"\s*a(?:é|e)re[ao]\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Nivel_Utilizacao"\s*:\s*"\s*alto\s*"',
                    '"Nivel_Utilizacao":"ALTO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Nivel_Utilizacao"\s*:\s*"\s*alto\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Nivel_Utilizacao"\s*:\s*"\s*m(é|e)dio\s*"',
                    '"Nivel_Utilizacao":"MEDIO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Nivel_Utilizacao"\s*:\s*"\s*m(é|e)dio\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Nivel_Utilizacao"\s*:\s*"\s*baixo\s*"',
                    '"Nivel_Utilizacao":"BAIXO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Nivel_Utilizacao"\s*:\s*"\s*baixo\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            mutations += [
                r"""
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Abertura_Sulco"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                    '"Abertura_Sulco":"SEM INFORMACAO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Abertura_Sulco"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            for campo in ("Tem_Caixa_Adubo", "Utilizou_Caixa_Adubo"):
                mutations += [
                    rf"""
                    ALTER TABLE raw_data_enum_normalized
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '(?i)"{campo}"\s*:\s*"\s*sim\s*"',
                        '"{campo}":"SIM"'
                    )
                    WHERE isValidJSON(data_value)
                      AND match(data_value, '(?i)"{campo}"\s*:\s*"\s*sim\s*"')
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                    """,
                    rf"""
                    ALTER TABLE raw_data_enum_normalized
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '(?i)"{campo}"\s*:\s*"\s*n(?:a|ã)o\s*"',
                        '"{campo}":"NAO"'
                    )
                    WHERE isValidJSON(data_value)
                      AND match(data_value, '(?i)"{campo}"\s*:\s*"\s*n(?:a|ã)o\s*"')
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                    """,
                ]

            for campo in ("Colhedora_Fabricante", "Tipo_Plataforma"):
                mutations += [
                    rf"""
                    ALTER TABLE raw_data_enum_normalized
                    UPDATE data_value = replaceRegexpAll(
                        data_value,
                        '"{campo}"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?\s*)"',
                        '"{campo}":"SEM INFORMACAO"'
                    )
                    WHERE isValidJSON(data_value)
                      AND match(data_value, '"{campo}"\s*:\s*"(?:\s*[\.,;:/\-]+\s*|0+(?:\.0+)?)"')
                    SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                    """,
                ]

            mutations += [
                r"""
                -- Primeiro, remover o acento: "Á VACUO" -> "A VACUO"
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '"Distribuicao_Semente"\s*:\s*"\s*Á\s+VACUO\s*"',
                    '"Distribuicao_Semente":"A VACUO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"Distribuicao_Semente"\s*:\s*"\s*Á\s+VACUO\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
                r"""
                -- Depois, garantir variações em caixa/espaço: tudo vira "A VACUO"
                ALTER TABLE raw_data_enum_normalized
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '(?i)"Distribuicao_Semente"\s*:\s*"\s*a\s+vacuo\s*"',
                    '"Distribuicao_Semente":"A VACUO"'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '(?i)"Distribuicao_Semente"\s*:\s*"\s*a\s+vacuo\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """,
            ]

            NormalizeEnums._run_mutations(clickhouse, mutations)

            logger.info("Enums normalizados com sucesso!")
            return True

        except Exception as e:
            logger.error("Erro ao executar normalize_enums", {"error": str(e)})
            raise
