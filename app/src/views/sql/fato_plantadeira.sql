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