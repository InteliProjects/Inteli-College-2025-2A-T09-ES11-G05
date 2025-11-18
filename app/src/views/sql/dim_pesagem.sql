CREATE OR REPLACE VIEW dim_pesagem AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'estadio_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'produto_utilizado_dessecacao'), ''),
        toString(timestamp)
    )) AS sk_pesagem,
    
    JSONExtractString(data_value, 'realizou_dessecacao') AS realizou_dessecacao,
    JSONExtractString(data_value, 'estadio_dessecacao') AS estadio_dessecacao,
    JSONExtractString(data_value, 'produto_utilizado_dessecacao') AS produto_utilizado_dessecacao,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'realizou_dessecacao') != '' 
   AND JSONExtractString(data_value, 'realizou_dessecacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'estadio_dessecacao') != ''
   AND JSONExtractString(data_value, 'estadio_dessecacao') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'produto_utilizado_dessecacao') != ''
   AND JSONExtractString(data_value, 'produto_utilizado_dessecacao') != 'SEM INFORMACAO');