CREATE OR REPLACE VIEW dim_inscricao AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        toString(timestamp)
    )) AS sk_inscricao,
    
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'bd_origem') AS bd_origem,
    JSONExtractString(data_value, 'data_ultima_edicao') AS data_ultima_edicao,
    toInt32OrNull(JSONExtractRaw(data_value, 'safra')) AS safra,
    JSONExtractString(data_value, 'categoria') AS categoria,
    toInt32OrNull(JSONExtractRaw(data_value, 'nacional')) AS nacional,
    toInt32OrNull(JSONExtractRaw(data_value, 'regional')) AS regional,
    toInt32OrNull(JSONExtractRaw(data_value, 'estadual')) AS estadual,
    JSONExtractString(data_value, 'titulo') AS titulo,
    JSONExtractString(data_value, 'patrocinador') AS patrocinador,
    JSONExtractString(data_value, 'situacao_inscricao') AS situacao_inscricao,
    JSONExtractString(data_value, 'area_media_auditada') AS area_media_auditada,
    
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
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'inscricao') != ''
  AND JSONExtractString(data_value, 'inscricao') != 'SEM INFORMACAO';