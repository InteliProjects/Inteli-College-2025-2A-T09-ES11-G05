CREATE OR REPLACE VIEW dim_area_inscrita AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'tipo_irrigacao_area_inscrita'), ''),
        toString(timestamp)
    )) AS sk_area_inscrita,
    
    JSONExtractString(data_value, 'tipo_irrigacao_area_inscrita') AS tipo_irrigacao_area_inscrita,
    JSONExtractString(data_value, 'turno_rega_area_inscrita') AS turno_rega_area_inscrita,
    JSONExtractString(data_value, 'sistema_plantio_area_inscrita') AS sistema_plantio_area_inscrita,
    JSONExtractString(data_value, 'tempo_exploracao_agricola_area_inscrita') AS tempo_exploracao_agricola_area_inscrita,
    JSONExtractString(data_value, 'modelo_producao_area_inscrita') AS modelo_producao_area_inscrita,
    JSONExtractString(data_value, 'utiliza_pratica_conservacao_area_inscrita') AS utiliza_pratica_conservacao_area_inscrita,
    JSONExtractString(data_value, 'pratica_conservacao_area_inscrita') AS pratica_conservacao_area_inscrita,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'tipo_irrigacao_area_inscrita') != ''
  AND JSONExtractString(data_value, 'tipo_irrigacao_area_inscrita') != 'SEM INFORMACAO';