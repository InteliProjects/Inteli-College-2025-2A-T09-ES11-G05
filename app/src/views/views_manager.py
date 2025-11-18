import os
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.logger.logger import logger
from infra.dw.clickhouse.clickhouse_client import ClickHouseClient


class ViewsManager:    
    @staticmethod
    def _get_sql_files_path():
        return Path(__file__).parent / "sql"
    
    @staticmethod
    def _execute_sql_file(client, file_path: Path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                sql_content = file.read()
                
            client.inject_sql(sql_content)
            logger.info(f"View created successfully: {file_path.stem}")
            return True
            
        except Exception as e:
            logger.error(f"Error at creating view {file_path.stem}: {e}")
            return False
    
    @classmethod
    def create_dimensions_only(cls):
        logger.info("Creating dimension views...")
        
        try:
            client = ClickHouseClient()
            sql_path = cls._get_sql_files_path()
            
            dimension_files = [
                "dim_data.sql",
                "dim_auditoria.sql", 
                "dim_historico_produtividade.sql",
                "dim_sementes.sql",
                "dim_pesagem.sql",
                "dim_tecnologia.sql",
                "dim_plantadeira.sql",
                "dim_pulverizador.sql",
                "dim_colhedora.sql",
                "dim_inscricao.sql",
                "dim_produtor.sql",
                "dim_consultor.sql",
                "dim_propriedade.sql",
                "dim_area_inscrita.sql"
            ]
            
            success_count = 0
            for filename in dimension_files:
                file_path = sql_path / filename
                if file_path.exists() and cls._execute_sql_file(client, file_path):
                    success_count += 1

            logger.info(f"{success_count}/{len(dimension_files)} dimensions created successfully")
            return success_count == len(dimension_files)
            
        except Exception as e:
            logger.error(f"General error creating dimensions: {e}")
            return False
    
    @classmethod
    def create_facts_only(cls):
        logger.info("Creating fact views...")
        
        try:
            client = ClickHouseClient()
            sql_path = cls._get_sql_files_path()
            
            fact_files = [
                "fato_auditoria.sql",
                "fato_historico_produtividade.sql",
                "fato_medicao.sql",
                "fato_sementes.sql",
                "fato_pesagem.sql",
                "fato_custos.sql",
                "fato_plantadeira.sql",
                "fato_pulverizador.sql",
                "fato_colhedora.sql",
                "fato_inscricao.sql"
            ]
            
            success_count = 0
            for filename in fact_files:
                file_path = sql_path / filename
                if file_path.exists() and cls._execute_sql_file(client, file_path):
                    success_count += 1

            logger.info(f"{success_count}/{len(fact_files)} facts created successfully")
            return success_count == len(fact_files)
            
        except Exception as e:
            logger.error(f"General error creating facts: {e}")
            return False
    
    @classmethod
    def create_all_views(cls):
        logger.info("Starting creation of the complete dimensional model...")
        
        dimensions_ok = cls.create_dimensions_only()
        
        if not dimensions_ok:
            logger.error("Failed to create dimensions. Stopping process.")
            return False
        
        facts_ok = cls.create_facts_only()
        
        if dimensions_ok and facts_ok:
            logger.info("Dimensional model created successfully!")
            return True
        else:
            logger.error("Partial failure in creating dimensional model")
            return False
    
    @classmethod
    def drop_all_views(cls):
        logger.info("Removing all views from the dimensional model...")
        
        try:
            client = ClickHouseClient()
            
            all_views = [
                "dim_data", "dim_auditoria", "dim_historico_produtividade",
                "dim_sementes", "dim_pesagem", "dim_tecnologia",
                "dim_plantadeira", "dim_pulverizador", "dim_colhedora",
                "dim_inscricao", "dim_produtor", "dim_consultor", 
                "dim_propriedade", "dim_area_inscrita",
                "fato_auditoria", "fato_historico_produtividade", "fato_medicao",
                "fato_sementes", "fato_pesagem", "fato_custos",
                "fato_plantadeira", "fato_pulverizador", "fato_colhedora",
                "fato_inscricao"
            ]
            
            success_count = 0
            for view_name in all_views:
                try:
                    client.inject_sql(f"DROP VIEW IF EXISTS {view_name}")
                    logger.info(f"View removed: {view_name}")
                    success_count += 1
                except Exception as e:
                    logger.error(f"Error removing {view_name}: {e}")

            logger.info(f"{success_count}/{len(all_views)} views removed successfully")
            return success_count == len(all_views)
            
        except Exception as e:
            logger.error(f"General error removing views: {e}")
            return False


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Gerenciador de Views Dimensionais')
    parser.add_argument(
        'action', 
        choices=['create_all', 'create_dims', 'create_facts', 'drop_all'],
        help='Ação a ser executada'
    )
    
    args = parser.parse_args()
    
    if args.action == 'create_all':
        ViewsManager.create_all_views()
    elif args.action == 'create_dims':
        ViewsManager.create_dimensions_only()
    elif args.action == 'create_facts':
        ViewsManager.create_facts_only()
    elif args.action == 'drop_all':
        ViewsManager.drop_all_views()


if __name__ == "__main__":
    main()