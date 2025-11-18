CREATE OR REPLACE VIEW fato_colhedora AS
SELECT
    cityHash64(concat(
        toString(timestamp),
        ifNull(JSONExtractString(data_value, 'inscricao'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_fabricante'), '')
    )) AS sk_fato_colhedora,
    
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'colhedora_fabricante'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_modelo'), ''),
        ifNull(JSONExtractString(data_value, 'colhedora_ano'), ''),
        toString(timestamp)
    )) AS sk_colhedora,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_volume_tanque_graneleiro_l')) AS volume_tanque_graneleiro_l,
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_largura_plataforma_pes')) AS largura_plataforma_pes,
    toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_velocidade_km_h')) AS velocidade_colhedora_km_h,
    
    JSONExtractString(data_value, 'inscricao') AS inscricao,
    JSONExtractString(data_value, 'colhedora_fabricante') AS colhedora_fabricante_contexto,
    JSONExtractString(data_value, 'colhedora_tipo_plataforma') AS tipo_plataforma_contexto,
    
    timestamp AS data_registro,
    data_tag

FROM raw_data_categorical_transformation
WHERE (JSONExtractString(data_value, 'colhedora_fabricante') != '' 
   AND JSONExtractString(data_value, 'colhedora_fabricante') != 'SEM INFORMACAO')
  AND (toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_volume_tanque_graneleiro_l')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_largura_plataforma_pes')) IS NOT NULL
    OR toFloat64OrNull(JSONExtractRaw(data_value, 'colhedora_velocidade_km_h')) IS NOT NULL);