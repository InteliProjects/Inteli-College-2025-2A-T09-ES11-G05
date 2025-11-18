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