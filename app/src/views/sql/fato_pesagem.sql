CREATE OR REPLACE VIEW fato_pesagem AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), '')
    )) AS sk_fato_pesagem,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'realizou_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'estadio_dessecacao'), ''),
        ifNull(JSONExtractString(data_value, 'produto_utilizado_dessecacao'), ''),
        toString(timestamp)
    )) AS sk_pesagem,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) AS peso_mil_graos_afericao_media_kg,
    
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'realizou_dessecacao') AS realizou_dessecacao_contexto,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) IS NOT NULL
  AND toFloat64OrNull(JSONExtractRaw(data_value, 'peso_mil_graos_afericao_media_kg')) > 0;