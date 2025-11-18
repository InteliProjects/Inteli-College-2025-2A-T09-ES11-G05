CREATE OR REPLACE VIEW dim_propriedade AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_propriedade'), ''),
        toString(timestamp)
    )) AS sk_propriedade,
    
    JSONExtractString(data_value, 'registro_car_propriedade') AS registro_car_propriedade,
    JSONExtractString(data_value, 'nome_propriedade') AS nome_propriedade,
    JSONExtractString(data_value, 'cidade_propriedade') AS cidade_propriedade,
    JSONExtractString(data_value, 'uf_propriedade') AS uf_propriedade,
    JSONExtractString(data_value, 'regiao_propriedade') AS regiao_propriedade,
    JSONExtractString(data_value, 'tamanho_propriedade') AS tamanho_propriedade,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'nome_propriedade') != ''
  AND JSONExtractString(data_value, 'nome_propriedade') != 'SEM INFORMACAO';