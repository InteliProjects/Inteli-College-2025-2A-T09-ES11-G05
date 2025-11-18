CREATE OR REPLACE VIEW dim_consultor AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_consultor'), ''),
        toString(timestamp)
    )) AS sk_consultor,
    
    JSONExtractString(data_value, 'nome_consultor') AS nome_consultor,
    JSONExtractString(data_value, 'data_nascimento_consultor') AS data_nascimento_consultor,
    JSONExtractString(data_value, 'genero_consultor') AS genero_consultor,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'nome_consultor') != ''
  AND JSONExtractString(data_value, 'nome_consultor') != 'SEM INFORMACAO';