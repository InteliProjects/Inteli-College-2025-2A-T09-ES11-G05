CREATE OR REPLACE VIEW dim_data AS
SELECT DISTINCT
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS unix_time,
    toDate(fromUnixTimestamp(timestamp)) AS data_completa,
    toYear(fromUnixTimestamp(timestamp)) AS ano,
    toMonth(fromUnixTimestamp(timestamp)) AS mes,
    toDayOfMonth(fromUnixTimestamp(timestamp)) AS dia,
    
    concat(toString(toYear(fromUnixTimestamp(timestamp))), '-', 
           lpad(toString(toMonth(fromUnixTimestamp(timestamp))), 2, '0')) AS ano_mes,
    
    CASE 
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (1,2,3) THEN 1
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (4,5,6) THEN 2
        WHEN toMonth(fromUnixTimestamp(timestamp)) IN (7,8,9) THEN 3
        ELSE 4
    END AS trimestre,
    
    CASE 
        WHEN toMonth(fromUnixTimestamp(timestamp)) <= 6 THEN 1
        ELSE 2
    END AS semestre,
    
    toDayOfWeek(fromUnixTimestamp(timestamp)) AS dia_da_semana,
    toDayOfYear(fromUnixTimestamp(timestamp)) AS dia_do_ano,
    toWeek(fromUnixTimestamp(timestamp)) AS semana_do_ano

FROM raw_data_categorical_transformation
WHERE timestamp > 0;