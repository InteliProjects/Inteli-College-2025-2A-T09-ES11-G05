CREATE OR REPLACE VIEW dim_tecnologia AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'usa_agricultura_precisao'), ''),
        ifNull(JSONExtractString(data_value, 'nivel_utilizacao'), ''),
        ifNull(JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao'), ''),
        toString(timestamp)
    )) AS sk_tecnologia,
    
    JSONExtractString(data_value, 'usa_agricultura_precisao') AS usa_agricultura_precisao,
    JSONExtractString(data_value, 'nivel_utilizacao') AS nivel_utilizacao,
    JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') AS tecnologia_agricultura_de_precisao,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'usa_agricultura_precisao') != '' 
   AND JSONExtractString(data_value, 'usa_agricultura_precisao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'nivel_utilizacao') != ''
   AND JSONExtractString(data_value, 'nivel_utilizacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') != ''
   AND JSONExtractString(data_value, 'tecnologia_agricultura_de_precisao') != 'SEM INFORMACAO');