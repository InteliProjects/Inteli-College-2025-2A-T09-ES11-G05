CREATE OR REPLACE VIEW fato_pulverizador AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), '')
    )) AS sk_fato_pulverizador,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'pulverizador_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'pulverizador_ano'), ''),
        toString(timestamp)
    )) AS sk_pulverizador,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_comprimento_barra_m')) AS comprimento_barra_m,
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_velocidade_km_h')) AS velocidade_pulverizador_km_h,
    toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_volume_tanque_l')) AS volume_tanque_l,
    
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'pulverizador_fabricante') AS pulverizador_fabricante_contexto,
    JSONExtractString(data_value, 'pulverizador_bicos') AS pulverizador_bicos_contexto,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'pulverizador_fabricante') != '' 
   AND JSONExtractString(data_value, 'pulverizador_fabricante') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_comprimento_barra_m')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_velocidade_km_h')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'pulverizador_volume_tanque_l')) IS NOT NULL);