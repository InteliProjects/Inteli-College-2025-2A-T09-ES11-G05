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