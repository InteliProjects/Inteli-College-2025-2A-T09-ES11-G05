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