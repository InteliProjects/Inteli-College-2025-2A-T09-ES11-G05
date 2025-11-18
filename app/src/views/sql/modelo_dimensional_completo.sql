CREATE OR REPLACE VIEW dim_data AS
SELECT DISTINCT
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS unix_time,
    toDate(fromUnixTimestamp(timestamp)) AS data_completa,
    toYear(fromUnixTimestamp(timestamp)) AS ano,
    toMonth(fromUnixTimestamp(timestamp)) AS mes,
    toDayOfMonth(fromUnixTimestamp(timestamp)) AS dia,
    concat(toString(toYear(fromUnixTimestamp(timestamp))), '-', 
           lpad(toString(toMonth(fromUnixTimestamp(timestamp))), 2, '0')) AS ano_mes,
    CASE 
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (1,2,3) THEN 1
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (4,5,6) THEN 2
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (7,8,9) THEN 3
        ELSE 4
    END AS trimestre,
    CASE 
        WHEN toMonth(fromUnixTimestamp(timestamp)) <= 6 THEN 1
        ELSE 2
    END AS semestre,
    toDayOfWeek(fromUnixTimestamp(timestamp)) AS dia_da_semana,
    toDayOfYear(fromUnixTimestamp(timestamp)) AS dia_do_ano,
    toWeek(fromUnixTimestamp(timestamp)) AS semana_do_ano
FROM raw_data_categorical_transformation
WHERE timestamp > 0;

CREATE OR REPLACE VIEW dim_auditoria AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'codigo_auditoria'), ''),
        toString(timestamp)
    )) AS sk_auditoria,
    JSONExtractString(data_value, 'codigo_auditoria') AS codigo_auditoria,
    toFloat64OrNull(JSONExtractRaw(data_value, 'latitude')) AS latitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'longitude')) AS longitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'altitude')) AS altitude,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'codigo_auditoria') != ''
  AND JSONExtractString(data_value, 'codigo_auditoria') != 'SEM INFORMACAO';

CREATE OR REPLACE VIEW dim_historico_produtividade AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'ciclo_maturacao_cultivar'), ''),
        toString(timestamp)
    )) AS sk_historico_produtividade,
    JSONExtractString(data_value, 'ciclo_maturacao_cultivar') AS ciclo_maturacao_cultivar,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != ''
  AND JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != 'SEM INFORMACAO';

CREATE OR REPLACE VIEW dim_sementes AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'procedencia_semente'), ''),
        ifNull(JSONExtractString(data_value, 'fatores_importancia_na_escolha_do_cultivar'), ''),
        ifNull(JSONExtractString(data_value, 'fator_01'), ''),
        toString(timestamp)
    )) AS sk_sementes,
    JSONExtractString(data_value, 'procedencia_semente') AS procedencia_semente,
    JSONExtractString(data_value, 'fatores_importancia_na_escolha_do_cultivar') AS fatores_importancia_na_escolha_do_cultivar,
    JSONExtractString(data_value, 'fator_01') AS fator_01,
    JSONExtractString(data_value, 'fator_02') AS fator_02,
    JSONExtractString(data_value, 'fator_03') AS fator_03,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'procedencia_semente') != '' 
   AND JSONExtractString(data_value, 'procedencia_semente') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'fatores_importancia_na_escolha_do_cultivar') != ''
   AND JSONExtractString(data_value, 'fatores_importancia_na_escolha_do_cultivar') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW dim_pesagem AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'estadio_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'produto_utilizado_dessecacao'), ''),
        toString(timestamp)
    )) AS sk_pesagem,
    JSONExtractString(data_value, 'realizou_dessecacao') AS realizou_dessecacao,
    JSONExtractString(data_value, 'estadio_dessecacao') AS estadio_dessecacao,
    JSONExtractString(data_value, 'produto_utilizado_dessecacao') AS produto_utilizado_dessecacao,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'realizou_dessecacao') != '' 
   AND JSONExtractString(data_value, 'realizou_dessecacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'estadio_dessecacao') != ''
   AND JSONExtractString(data_value, 'estadio_dessecacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'produto_utilizado_dessecacao') != ''
   AND JSONExtractString(data_value, 'produto_utilizado_dessecacao') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW dim_tecnologia AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'usa_agricultura_precisao'), ''),
        ifNull(JSONExtractString(data_value, 'nivel_utilizacao'), ''),
        ifNull(JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao'), ''),
        toString(timestamp)
    )) AS sk_tecnologia,
    JSONExtractString(data_value, 'usa_agricultura_precisao') AS usa_agricultura_precisao,
    JSONExtractString(data_value, 'nivel_utilizacao') AS nivel_utilizacao,
    JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') AS tecnologia_agricultura_de_precisao,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'usa_agricultura_precisao') != '' 
   AND JSONExtractString(data_value, 'usa_agricultura_precisao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'nivel_utilizacao') != ''
   AND JSONExtractString(data_value, 'nivel_utilizacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') != ''
   AND JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW dim_plantadeira AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'plantadeira_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'plantadeira_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'plantadeira_ano'), ''),
        ifNull(JSONExtractString(data_value, 'distribuicao_semente'), ''),
        toString(timestamp)
    )) AS sk_plantadeira,
    JSONExtractString(data_value, 'plantadeira_fabricante') AS plantadeira_fabricante,
    JSONExtractString(data_value, 'plantadeira_modelo') AS plantadeira_modelo,
    JSONExtractString(data_value, 'plantadeira_ano') AS plantadeira_ano,
    JSONExtractString(data_value, 'distribuicao_semente') AS distribuicao_semente,
    JSONExtractString(data_value, 'tem_caixa_adubo') AS tem_caixa_adubo,
    JSONExtractString(data_value, 'utilizou_caixa_adubo') AS utilizou_caixa_adubo,
    JSONExtractString(data_value, 'abertura_sulco') AS abertura_sulco,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'plantadeira_fabricante') != '' 
   AND JSONExtractString(data_value, 'plantadeira_fabricante') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'plantadeira_modelo') != ''
   AND JSONExtractString(data_value, 'plantadeira_modelo') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW dim_pulverizador AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_ano'), ''),
        toString(timestamp)
    )) AS sk_pulverizador,
    JSONExtractString(data_value, 'pulverizador_fabricante') AS pulverizador_fabricante,
    JSONExtractString(data_value, 'pulverizador_modelo') AS pulverizador_modelo,
    JSONExtractString(data_value, 'pulverizador_ano') AS pulverizador_ano,
    JSONExtractString(data_value, 'pulverizador_bicos') AS pulverizador_bicos,
    JSONExtractString(data_value, 'bico_pulv_1') AS bico_pulv_1,
    JSONExtractString(data_value, 'bico_pulv_2') AS bico_pulv_2,
    JSONExtractString(data_value, 'bico_pulv_3') AS bico_pulv_3,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'pulverizador_fabricante') != '' 
   AND JSONExtractString(data_value, 'pulverizador_fabricante') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'pulverizador_modelo') != ''
   AND JSONExtractString(data_value, 'pulverizador_modelo') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW dim_colhedora AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'colhedora_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_ano'), ''),
        toString(timestamp)
    )) AS sk_colhedora,
    JSONExtractString(data_value, 'colhedora_fabricante') AS colhedora_fabricante,
    JSONExtractString(data_value, 'colhedora_modelo') AS colhedora_modelo,
    JSONExtractString(data_value, 'colhedora_ano') AS colhedora_ano,
    JSONExtractString(data_value, 'colhedora_tipo_plataforma') AS colhedora_tipo_plataforma,
    cityHash64(toString(timestamp)) AS sk_data,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'colhedora_fabricante') != '' 
   AND JSONExtractString(data_value, 'colhedora_fabricante') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'colhedora_modelo') != ''
   AND JSONExtractString(data_value, 'colhedora_modelo') != 'SEM INFORMACAO');

CREATE OR REPLACE VIEW fato_auditoria AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'codigo_auditoria'), ''),
        ifNull(JSONExtractString(data_value, 'inscricao'), '')
    )) AS sk_fato_auditoria,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'codigo_auditoria'), ''),
        toString(timestamp)
    )) AS sk_auditoria,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'media_medicao_area_auditada_ha')) AS area_media_auditada_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'materia_seca_kg_ha')) AS materia_seca_kg_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'perda_colheita_sc_ha')) AS perda_colheita_sc_ha,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'codigo_auditoria') AS codigo_auditoria_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'codigo_auditoria') != ''
  AND JSONExtractString(data_value, 'codigo_auditoria') != 'SEM INFORMACAO'
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'media_medicao_area_auditada_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'materia_seca_kg_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'perda_colheita_sc_ha')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_historico_produtividade AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'ciclo_maturacao_cultivar'), '')
    )) AS sk_fato_historico_produtividade,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'ciclo_maturacao_cultivar'), ''),
        toString(timestamp)
    )) AS sk_historico_produtividade,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_retrasada_kg_ha')) AS produtividade_media_retrasada_kg_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_passada_kg_ha')) AS produtividade_media_passada_kg_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_atual_kg_ha')) AS produtividade_media_atual_kg_ha,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'ciclo_maturacao_cultivar') AS ciclo_maturacao_cultivar_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != ''
  AND JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != 'SEM INFORMACAO'
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_retrasada_kg_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_passada_kg_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_media_atual_kg_ha')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_medicao AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), '')
    )) AS sk_fato_medicao,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'populacao_plantas_calculada_ha')) AS populacao_plantas_calculada_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'media_vagens_planta')) AS media_vagens_planta,
    toFloat64OrNull(JSONExtractRaw(data_value, 'graos_por_vagem_01')) AS graos_por_vagem_01,
    toFloat64OrNull(JSONExtractRaw(data_value, 'graos_por_vagem_02')) AS graos_por_vagem_02,
    toFloat64OrNull(JSONExtractRaw(data_value, 'graos_por_vagem_03')) AS graos_por_vagem_03,
    toFloat64OrNull(JSONExtractRaw(data_value, 'media_stand_plantas')) AS media_stand_plantas,
    toFloat64OrNull(JSONExtractRaw(data_value, 'media_altura_plantas')) AS media_altura_plantas_cm,
    toFloat64OrNull(JSONExtractRaw(data_value, 'media_insercao_primeira_vagem')) AS media_insercao_primeira_vagem_cm,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (toFloat64OrNull(JSONExtractRaw(data_value, 'populacao_plantas_calculada_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'media_vagens_planta')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'graos_por_vagem_01')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'media_stand_plantas')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'media_altura_plantas')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'media_insercao_primeira_vagem')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_sementes AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'procedencia_semente'), '')
    )) AS sk_fato_sementes,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'procedencia_semente'), ''),
        ifNull(JSONExtractString(data_value, 'fatores_importancia_na_escolha_do_cultivar'), ''),
        ifNull(JSONExtractString(data_value, 'fator_01'), ''),
        toString(timestamp)
    )) AS sk_sementes,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_01')) AS peso_fator_01_kg,
    toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_02')) AS peso_fator_02_kg,
    toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_03')) AS peso_fator_03_kg,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'procedencia_semente') AS procedencia_semente_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'procedencia_semente') != '' 
   AND JSONExtractString(data_value, 'procedencia_semente') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_01')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_02')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'peso_fator_03')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_pesagem AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), '')
    )) AS sk_fato_pesagem,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'estadio_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'produto_utilizado_dessecacao'), ''),
        toString(timestamp)
    )) AS sk_pesagem,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) AS peso_mil_graos_afericao_media_kg,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'realizou_dessecacao') AS realizou_dessecacao_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) IS NOT NULL
  AND toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) > 0;

CREATE OR REPLACE VIEW fato_custos AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), '')
    )) AS sk_fato_custos,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custos_area_audit')) AS custos_area_audit_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mao_de_obra')) AS custo_mao_de_obra_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mecanizacao')) AS custo_mecanizacao_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_adubacao_corretivos')) AS custo_adubacao_corretivos_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_defensivos')) AS custo_defensivos_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_beneficiamentos')) AS custo_beneficiamentos_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_semente')) AS custo_semente_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_total_ha')) AS custo_total_ha_reais,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_total_sc')) AS custo_total_sc_reais,
    (toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mao_de_obra')) + 
     toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mecanizacao')) + 
     toFloat64OrNull(JSONExtractRaw(data_value, 'custo_adubacao_corretivos')) + 
     toFloat64OrNull(JSONExtractRaw(data_value, 'custo_defensivos')) + 
     toFloat64OrNull(JSONExtractRaw(data_value, 'custo_beneficiamentos')) + 
     toFloat64OrNull(JSONExtractRaw(data_value, 'custo_semente'))) AS custo_total_calculado_reais,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (toFloat64OrNull(JSONExtractRaw(data_value, 'custos_area_audit')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mao_de_obra')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_mecanizacao')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_adubacao_corretivos')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_defensivos')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_beneficiamentos')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_semente')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_total_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_total_sc')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_plantadeira AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'plantadeira_fabricante'), '')
    )) AS sk_fato_plantadeira,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'plantadeira_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'plantadeira_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'plantadeira_ano'), ''),
        ifNull(JSONExtractString(data_value, 'distribuicao_semente'), ''),
        toString(timestamp)
    )) AS sk_plantadeira,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'numero_linhas')) AS numero_linhas,
    toFloat64OrNull(JSONExtractRaw(data_value, 'velocidade_plantadeira_km_h')) AS velocidade_plantadeira_km_h,
    toFloat64OrNull(JSONExtractRaw(data_value, 'potencia_trator_cv')) AS potencia_trator_cv,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'plantadeira_fabricante') AS plantadeira_fabricante_contexto,
    JSONExtractString(data_value, 'abertura_sulco') AS abertura_sulco_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'plantadeira_fabricante') != '' 
   AND JSONExtractString(data_value, 'plantadeira_fabricante') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'numero_linhas')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'velocidade_plantadeira_km_h')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'potencia_trator_cv')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_pulverizador AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), '')
    )) AS sk_fato_pulverizador,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_ano'), ''),
        toString(timestamp)
    )) AS sk_pulverizador,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_comprimento_barra_m')) AS comprimento_barra_m,
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_velocidade_km_h')) AS velocidade_pulverizador_km_h,
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_volume_tanque_l')) AS volume_tanque_l,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'pulverizador_fabricante') AS pulverizador_fabricante_contexto,
    JSONExtractString(data_value, 'pulverizador_bicos') AS pulverizador_bicos_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'pulverizador_fabricante') != '' 
   AND JSONExtractString(data_value, 'pulverizador_fabricante') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_comprimento_barra_m')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_velocidade_km_h')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_volume_tanque_l')) IS NOT NULL);

CREATE OR REPLACE VIEW fato_colhedora AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_fabricante'), '')
    )) AS sk_fato_colhedora,
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'colhedora_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_ano'), ''),
        toString(timestamp)
    )) AS sk_colhedora,
    cityHash64(toString(timestamp)) AS sk_data,
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_volume_tanque_graneleiro_l')) AS volume_tanque_graneleiro_l,
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_largura_plataforma_pes')) AS largura_plataforma_pes,
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_velocidade_km_h')) AS velocidade_colhedora_km_h,
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'colhedora_fabricante') AS colhedora_fabricante_contexto,
    JSONExtractString(data_value, 'colhedora_tipo_plataforma') AS tipo_plataforma_contexto,
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'colhedora_fabricante') != '' 
   AND JSONExtractString(data_value, 'colhedora_fabricante') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_volume_tanque_graneleiro_l')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_largura_plataforma_pes')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_velocidade_km_h')) IS NOT NULL);