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