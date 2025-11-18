import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from pipeline import Pipeline
from infra import ClickHouseClient
from .logger.logger import logger


class PipelineManager:
    @staticmethod
    def reset_all_tables():
        Pipeline.reset_all_tables()
        logger.info("Pipeline reset completed successfully")

    @staticmethod
    def execute_incremental():
        Pipeline.execute(mode="append")

    @staticmethod
    def execute_reset():
        Pipeline.execute(mode="reset")

    @staticmethod
    def execute_auto():
        Pipeline.execute(mode="auto")

    @staticmethod
    def show_table_status():
        logger.info("Checking pipeline table status")
        clickhouse = ClickHouseClient()
        try:
            for table_name in Pipeline.INTERMEDIATE_TABLES:
                exists = clickhouse.table_exists(table_name)
                if exists:
                    count = clickhouse.get_table_count(table_name)
                    logger.info("Table status", {"table": table_name, "status": "exists", "count": count})
                else:
                    logger.info("Table status", {"table": table_name, "status": "not_exists"})
        finally:
            clickhouse.close()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Pipeline Manager")
    parser.add_argument(
        "command",
        choices=["reset", "incremental", "auto", "status", "reset-tables"],
        help="Comando a ser executado",
    )

    args = parser.parse_args()

    if args.command == "reset":
        PipelineManager.execute_reset()
    elif args.command == "incremental":
        PipelineManager.execute_incremental()
    elif args.command == "auto":
        PipelineManager.execute_auto()
    elif args.command == "status":
        PipelineManager.show_table_status()
    elif args.command == "reset-tables":
        PipelineManager.reset_all_tables()
