CREATE OR REPLACE VIEW dim_auditoria AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'codigo_auditoria'), ''),
        toString(timestamp)
    )) AS sk_auditoria,
    
    JSONExtractString(data_value, 'codigo_auditoria') AS codigo_auditoria,
    toFloat64OrNull(JSONExtractRaw(data_value, 'latitude')) AS latitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'longitude')) AS longitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'altitude')) AS altitude,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'codigo_auditoria') != ''
  AND JSONExtractString(data_value, 'codigo_auditoria') != 'SEM INFORMACAO';