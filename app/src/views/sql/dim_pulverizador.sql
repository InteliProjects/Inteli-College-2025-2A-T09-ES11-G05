CREATE OR REPLACE VIEW dim_pulverizador AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_ano'), ''),
        toString(timestamp)
    )) AS sk_pulverizador,
    
    JSONExtractString(data_value, 'pulverizador_fabricante') AS pulverizador_fabricante,
    JSONExtractString(data_value, 'pulverizador_modelo') AS pulverizador_modelo,
    JSONExtractString(data_value, 'pulverizador_ano') AS pulverizador_ano,
    JSONExtractString(data_value, 'pulverizador_bicos') AS pulverizador_bicos,
    JSONExtractString(data_value, 'bico_pulv_1') AS bico_pulv_1,
    JSONExtractString(data_value, 'bico_pulv_2') AS bico_pulv_2,
    JSONExtractString(data_value, 'bico_pulv_3') AS bico_pulv_3,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'pulverizador_fabricante') != '' 
   AND JSONExtractString(data_value, 'pulverizador_fabricante') != 'SEM INFORMACAO')
   OR (JSONExtractString(data_value, 'pulverizador_modelo') != ''
   AND JSONExtractString(data_value, 'pulverizador_modelo') != 'SEM INFORMACAO');