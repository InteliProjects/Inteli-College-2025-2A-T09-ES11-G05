from infra import ClickHouseClient
from utils import logger


class RemoveColumns:
    DROP_KEYS = [
        "cpf_cnpj_produtor",
        "email_produtor",
        "fone1_produtor",
        "fone2_produtor",
        "cep_produtor",
        "endereco_produtor",
        "numero_endereco_produtor",
        "complemento_endereco_produtor",
        "bairro_produtor",
        "cidade_produtor",
        "uf_produtor",
        "regiao_produtor",
        "cpf_cnpj_consultor",
        "email_consultor",
        "fone1_consultor",
        "fone2_consultor",
        "cep_consultor",
        "endereco_consultor",
        "numero_endereco_consultor",
        "complemento_endereco_consultor",
        "bairro_consultor",
        "cidade_consultor",
        "uf_consultor",
        "regiao_consultor",
        "nome_autor",
        "cpf_cnpj_autor",
        "email_autor",
        "data_nascimento_autor",
        "genero_autor",
        "fone1_autor",
        "fone2_autor",
        "cep_autor",
        "endereco_autor",
        "numero_endereco_autor",
        "complemento_endereco_autor",
        "bairro_autor",
        "cidade_autor",
        "uf_autor",
        "regiao_autor",
        "gleba_propriedade",
        "colheita_custo",
        "data_inscricao",
        "auditoria",
        "stand_plantas_medicao_01",
        "stand_plantas_medicao_02",
        "stand_plantas_medicao_03",
        "altura_plantas_medicao_01",
        "altura_plantas_medicao_02",
        "altura_plantas_medicao_03",
        "insercao_primeira_vagem_medicao_01",
        "insercao_primeira_vagem_medicao_02",
        "insercao_primeira_vagem_medicao_03",
        "armazem",
        "nome_armazem",
        "cidade_armazem",
        "uf_armazem",
        "distancia_lavoura_armazem_km",
        "horario_romaneio_entrada_armazem",
        "horario_romaneio_saida_armazem",
        "placa_caminhao",
        "nome_condutor_caminhao",
        "balanca",
        "fabricante_e_modelo_balanca",
        "certificado_calibracao",
        "selo_inmetro",
        "preparo_colheita",
        "peso_mil_graos_afericao_01_kg",
        "peso_mil_graos_afericao_02_kg",
        "peso_mil_graos_afericao_03_kg",
        "medicao_area_auditada_01_ha",
        "medicao_area_auditada_02_ha",
        "medicao_area_auditada_03_ha",
        "plsd",
        "plcdi",
        "plcdiu",
        "custos_area_audit",
        "peso_bruto_kg",
        "tara_caminhao_kg",
        "umidade_kg",
        "impureza_kg",
        "quebrados_kg",
        "esverdeados_kg",
        "avariados_total_kg",
        "coletou_solo",
        "coletou_graos",
        "resultados_finais",
        "sementes",
        "pesagem_classificacao",
        "utlizou_refugio",
        "Fabricante_Cultivar_Refugio",
        "Fabricante_Cultivar_Refugio",
        "modulo_agroquimicos",
        "tecnologia",
        "plantadeira",
        "colhedora",
        "medicoes",
        "produtividade_final_sc_ha.1",
        "data_inscricao",
        "historico_gleba",
    ]

    @staticmethod
    def execute(clickhouse: ClickHouseClient, incremental: bool = False):
        logger.info("Starting column removal process", {"incremental": incremental, "columns_to_remove": len(RemoveColumns.DROP_KEYS)})
        
        try:
            if incremental:
                logger.info("Appending data for column removal", {"source": "raw_data_normalize_keys", "target": "raw_data_remove_columns"})
                clickhouse.append_data_from_table(
                    "raw_data_normalize_keys", "raw_data_remove_columns"
                )
            else:
                logger.info("Copying table for column removal", {"source": "raw_data_normalize_keys", "target": "raw_data_remove_columns"})
                clickhouse.copy_table(
                    "raw_data_normalize_keys", "raw_data_remove_columns"
                )

            drop_list_sql = ", ".join(f"'{k}'" for k in RemoveColumns.DROP_KEYS)

            query = f"""
            ALTER TABLE raw_data_remove_columns
            UPDATE data_value =
                IF(
                    isValidJSON(data_value),
                    concat(
                        '{{',
                        arrayStringConcat(
                            arrayMap(
                                (k, v) -> concat('"', k, '":', v),
                                arrayFilter(
                                    k -> NOT (k IN ({drop_list_sql})),
                                    JSONExtractKeysAndValuesRaw(data_value).1
                                ),
                                arrayFilter(
                                    (v, k) -> NOT (k IN ({drop_list_sql})),
                                    JSONExtractKeysAndValuesRaw(data_value).2,
                                    JSONExtractKeysAndValuesRaw(data_value).1
                                )
                            ),
                            ','
                        ),
                        '}}'
                    ),
                    data_value
                )
            WHERE isValidJSON(data_value)
            SETTINGS mutations_sync = 1, max_memory_usage = 2000000000
            """
            logger.info("Executing column removal query")
            clickhouse.inject_sql(query)
            logger.info("Columns removed successfully")
            return True

        except Exception as e:
            logger.error("Error executing column removal", {"error": str(e)})
            raise
