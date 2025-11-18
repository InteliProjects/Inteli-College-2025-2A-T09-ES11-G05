CREATE OR REPLACE VIEW dim_historico_produtividade AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'ciclo_maturacao_cultivar'), ''),
        toString(timestamp)
    )) AS sk_historico_produtividade,
    
    JSONExtractString(data_value, 'ciclo_maturacao_cultivar') AS ciclo_maturacao_cultivar,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != ''
  AND JSONExtractString(data_value, 'ciclo_maturacao_cultivar') != 'SEM INFORMACAO';