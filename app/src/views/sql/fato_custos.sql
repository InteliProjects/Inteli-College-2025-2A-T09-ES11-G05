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