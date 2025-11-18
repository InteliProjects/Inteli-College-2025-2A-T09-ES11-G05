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