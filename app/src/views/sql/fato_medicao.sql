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