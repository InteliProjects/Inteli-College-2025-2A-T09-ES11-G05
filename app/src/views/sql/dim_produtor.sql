CREATE OR REPLACE VIEW dim_produtor AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_produtor'), ''),
        toString(timestamp)
    )) AS sk_produtor,
    
    JSONExtractString(data_value, 'nome_produtor') AS nome_produtor,
    JSONExtractString(data_value, 'data_nascimento_produtor') AS data_nascimento_produtor,
    JSONExtractString(data_value, 'genero_produtor') AS genero_produtor,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'nome_produtor') != ''
  AND JSONExtractString(data_value, 'nome_produtor') != 'SEM INFORMACAO';