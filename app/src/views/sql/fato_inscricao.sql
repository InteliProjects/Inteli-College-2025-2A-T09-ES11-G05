CREATE OR REPLACE VIEW fato_inscricao AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'nome_produtor'), '')
    )) AS sk_fato_inscricao,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        toString(timestamp)
    )) AS sk_inscricao,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_produtor'), ''),
        toString(timestamp)
    )) AS sk_produtor,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_consultor'), ''),
        toString(timestamp)
    )) AS sk_consultor,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_propriedade'), ''),
        toString(timestamp)
    )) AS sk_propriedade,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'tipo_irrigacao_area_inscrita'), ''),
        toString(timestamp)
    )) AS sk_area_inscrita,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_final_sc_ha')) AS produtividade_final_sc_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'custo_producao_reais_ha')) AS custo_producao_reais_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'valor_medio_venda')) AS valor_medio_venda,
    toFloat64OrNull(JSONExtractRaw(data_value, 'total_area_cultivada_soja_propriedade')) AS total_area_cultivada_soja_propriedade_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'area_agricultavel_propriedade')) AS area_agricultavel_propriedade_ha,
    toFloat64OrNull(JSONExtractRaw(data_value, 'area_cultivada_soja_propriedade')) AS area_cultivada_soja_propriedade_ha,
    
    JSONExtractString(data_value, 'inscricao') AS inscricao_contexto,
    JSONExtractString(data_value, 'nome_produtor') AS nome_produtor_contexto,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'inscricao') != ''
  AND JSONExtractString(data_value, 'inscricao') != 'SEM INFORMACAO'
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'produtividade_final_sc_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'custo_producao_reais_ha')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'valor_medio_venda')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'total_area_cultivada_soja_propriedade')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'area_agricultavel_propriedade')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'area_cultivada_soja_propriedade')) IS NOT NULL);