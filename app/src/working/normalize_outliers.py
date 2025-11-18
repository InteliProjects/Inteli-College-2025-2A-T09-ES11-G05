from utils import logger
from infra import ClickHouseClient


class NormalizeOutliers:
    """
    Normaliza outliers/casos óbvios em campos numéricos dentro do JSON de data_value,
    escrevendo o resultado em `raw_data_outliers_normalized` (cópia mutável de
    `raw_data_enum_normalized`).

    Tabelas:
      - raw_data_outliers_normalized(timestamp UInt64, data_value String, data_tag String, created_at DateTime)
      - qa_flags(timestamp UInt64, rule String, field String, flag_value String, details String, created_at DateTime)

    Regras:
      - Zeros "faltantes" (ex.: custo, preço, produtividade) → null.
      - Zeros fisicamente impossíveis (ex.: espaçamento, população) → null.
      - Valores negativos nos campos monitorados → gera flag em qa_flags (não altera JSON).
    """

    ZERO_AS_NULL_FIELDS = [
        "custo_producao_reais_ha",
        "valor_medio_venda",
        "produtividade_final_sc_ha",
    ]
    IMPOSSIBLE_ZERO_FIELDS = [
        "espacamento_entre_linhas_cm",
        "populacao_almejadas_plantas_ha",
        "quantidade_sementes_kg_ha",
    ]
    NO_NEGATIVE_FIELDS = (
        ZERO_AS_NULL_FIELDS
        + IMPOSSIBLE_ZERO_FIELDS
    )

    TARGET_TABLE = "raw_data_outliers_normalized"
    SOURCE_TABLE = "raw_data_enum_normalized"
    QA_TABLE = "qa_flags"


    @staticmethod
    def _ensure_tables(clickhouse: ClickHouseClient):
        logger.info("[NormalizeOutliers] Garantindo tabelas alvo/flags...")

        clickhouse.inject_sql(
            rf"""
            CREATE TABLE IF NOT EXISTS {NormalizeOutliers.TARGET_TABLE}
            (
              timestamp UInt64,
              data_value String,
              data_tag String,
              created_at DateTime DEFAULT now()
            )
            ENGINE = MergeTree
            ORDER BY (timestamp, data_tag)
            SETTINGS index_granularity = 8192
            """
        )

        clickhouse.inject_sql(
            rf"""
            CREATE TABLE IF NOT EXISTS {NormalizeOutliers.QA_TABLE}
            (
              timestamp UInt64,
              rule String,
              field String,
              flag_value String,
              details String,
              created_at DateTime DEFAULT now()
            )
            ENGINE = MergeTree
            ORDER BY (timestamp, rule, field)
            SETTINGS index_granularity = 8192
            """
        )

        logger.info(f"[NormalizeOutliers] Tabelas prontas ({NormalizeOutliers.TARGET_TABLE}, {NormalizeOutliers.QA_TABLE}).")

    @staticmethod
    def _load_source(clickhouse: ClickHouseClient, incremental: bool):
        """
        Copia os dados da fonte (enum_normalized) para o alvo (outliers_normalized).
        - RESET: TRUNCATE + INSERT SELECT *
        - INCREMENTAL: insere apenas (timestamp,data_tag) que não existem ainda no alvo
        """
        if incremental:
            logger.info("[NormalizeOutliers] INCREMENTAL: append por anti-join de (timestamp,data_tag).")
            clickhouse.inject_sql(
                rf"""
                INSERT INTO {NormalizeOutliers.TARGET_TABLE} (timestamp, data_value, data_tag)
                SELECT s.timestamp, s.data_value, s.data_tag
                FROM {NormalizeOutliers.SOURCE_TABLE} s
                LEFT JOIN {NormalizeOutliers.TARGET_TABLE} t
                    ON t.timestamp = s.timestamp AND t.data_tag = s.data_tag
                WHERE t.timestamp IS NULL
                """
            )
        else:
            logger.info("[NormalizeOutliers] RESET: copy (TRUNCATE + INSERT SELECT *).")
            clickhouse.inject_sql(f"TRUNCATE TABLE IF EXISTS {NormalizeOutliers.TARGET_TABLE}")
            clickhouse.inject_sql(
                rf"""
                INSERT INTO {NormalizeOutliers.TARGET_TABLE} (timestamp, data_value, data_tag)
                SELECT timestamp, data_value, data_tag
                FROM {NormalizeOutliers.SOURCE_TABLE}
                """
            )

    @staticmethod
    def _run_mutations(clickhouse: ClickHouseClient, queries: list[str]) -> None:
        for i, q in enumerate(queries, 1):
            logger.info(f"[NormalizeOutliers] Executando mutação {i}/{len(queries)}")
            clickhouse.inject_sql(q)


    @staticmethod
    def _normalize_zeroes_to_null(clickhouse: ClickHouseClient, fields: list[str]):
        """
        Converte zeros (numéricos e strings) para null. Evita lookahead (?=...)
        usando grupos de captura + backreferences.
        """
        if not fields:
            return

        mutations: list[str] = []
        tgt = NormalizeOutliers.TARGET_TABLE

        for campo in fields:
            mutations.append(
                rf"""
                ALTER TABLE {tgt}
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '("{campo}"\s*:\s*)0(?:\.0+)?([\s,}}])',
                    '\1null\2'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"{campo}"\s*:\s*0(?:\.0+)?([\s,}}])')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """
            )

            mutations.append(
                rf"""
                ALTER TABLE {tgt}
                UPDATE data_value = replaceRegexpAll(
                    data_value,
                    '("{campo}"\s*:\s*)"\s*0(?:\.0+)?\s*"',
                    '\1null'
                )
                WHERE isValidJSON(data_value)
                  AND match(data_value, '"{campo}"\s*:\s*"\s*0(?:\.0+)?\s*"')
                SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
                """
            )

        NormalizeOutliers._run_mutations(clickhouse, mutations)

    @staticmethod
    def _flag_negatives(clickhouse: ClickHouseClient, fields: list[str]):
        """
        Gera flags para valores negativos (não altera JSON).
        Casa padrões do tipo:  "campo": -123  ou  "campo": -12.34
        """
        if not fields:
            return

        tgt = NormalizeOutliers.TARGET_TABLE
        qa = NormalizeOutliers.QA_TABLE

        for campo in fields:
            logger.info(f"[NormalizeOutliers] Flag de negativos para {campo}")
            clickhouse.inject_sql(
                rf"""
                INSERT INTO {qa} (timestamp, rule, field, flag_value, details)
                SELECT t.timestamp,
                       'NEGATIVE_VALUE' AS rule,
                       '{campo}'        AS field,
                       '-value'         AS flag_value,
                       'Valor negativo detectado no JSON' AS details
                FROM {tgt} AS t
                WHERE isValidJSON(t.data_value)
                  AND match(t.data_value, '"{campo}"\s*:\s*-\d')
                """
            )


    @staticmethod
    def execute(
        clickhouse: ClickHouseClient,
        incremental: bool = False,
        zero_as_null_fields: list[str] | None = None,
        impossible_zero_fields: list[str] | None = None,
        no_negative_fields: list[str] | None = None,
    ):
        logger.info("Iniciando normalize_outliers...")
        try:
            NormalizeOutliers._ensure_tables(clickhouse)
            NormalizeOutliers._load_source(clickhouse, incremental=incremental)

            zero_as_null = zero_as_null_fields or NormalizeOutliers.ZERO_AS_NULL_FIELDS
            impossible_zero = impossible_zero_fields or NormalizeOutliers.IMPOSSIBLE_ZERO_FIELDS
            no_negatives = no_negative_fields or NormalizeOutliers.NO_NEGATIVE_FIELDS

            if zero_as_null:
                logger.info("[NormalizeOutliers] Normalizando zeros → null (faltantes).")
                NormalizeOutliers._normalize_zeroes_to_null(clickhouse, zero_as_null)

            if impossible_zero:
                logger.info("[NormalizeOutliers] Normalizando zeros impossíveis → null.")
                NormalizeOutliers._normalize_zeroes_to_null(clickhouse, impossible_zero)

            if no_negatives:
                NormalizeOutliers._flag_negatives(clickhouse, no_negatives)

            logger.info("Outliers normalizados com sucesso!")
            return True

        except Exception as e:
            logger.error("Erro ao executar normalize_outliers", {"error": str(e)})
            raise
