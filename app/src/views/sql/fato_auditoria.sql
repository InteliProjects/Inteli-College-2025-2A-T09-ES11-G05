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