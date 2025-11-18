import logging
from logging.handlers import RotatingFileHandler
import os
import time
from pathlib import Path
from .log import Log
import json


class Logger:
    def __init__(self, filename: str, service: str):
        self._logger = logging.getLogger(f"{service}_logger")
        self._logger.setLevel(logging.INFO)
        self._logger.handlers.clear()
        self._logger.propagate = False
        self.service = service

        PROJECT_ROOT = Path(__file__).resolve().parents[3]
        log_dir = PROJECT_ROOT / "logs"
        os.makedirs(log_dir, exist_ok=True)
        filename = os.path.join(log_dir, filename)

        file_handler = RotatingFileHandler(
            maxBytes=5 * 1024 * 1024, backupCount=3, filename=filename  # 5 MB
        )
        file_handler.setLevel(logging.INFO)
        self._logger.addHandler(file_handler)

        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(logging.INFO)
        formatter = logging.Formatter("%(message)s")
        stream_handler.setFormatter(formatter)
        self._logger.addHandler(stream_handler)

    def info(self, message: str, context: dict | None = None):
        self._log("info", message, context)

    def error(self, message: str, context: dict | None = None):
        self._log("error", message, context)

    def warning(self, message: str, context: dict | None = None):
        self._log("warning", message, context)

    def critical(self, message: str, context: dict | None = None):
        self._log("critical", message, context)

    def debug(self, message: str, context: dict | None = None):
        self._log("debug", message, context)

    def metric(
        self,
        metric_name: str,
        metric_value: float,
        metric_type: str = "gauge",
        context: dict | None = None,
    ):
        """Log de métricas específicas para Grafana"""
        if context is None:
            context = {}

        context.update(
            {
                "metric_name": metric_name,
                "metric_value": metric_value,
                "metric_type": metric_type,
                "metric_timestamp": time.time(),
            }
        )

        self._log("info", f"Metric: {metric_name} = {metric_value}", context)

    def performance(
        self, operation: str, duration_ms: float, context: dict | None = None
    ):
        """Log de performance para análise de tempo de execução"""
        if context is None:
            context = {}

        context.update(
            {
                "operation": operation,
                "duration_ms": duration_ms,
                "performance_metric": True,
            }
        )

        self._log("info", f"Performance: {operation} took {duration_ms}ms", context)

    def _log(self, level: str, message: str, context: dict | None = None):
        # Enriquecer contexto com métricas para Grafana
        if context is None:
            context = {}

        # Adicionar métricas padrão
        context.update(
            {
                "hostname": os.getenv("HOSTNAME", "localhost"),
                "environment": os.getenv("ENVIRONMENT", "development"),
            }
        )

        log = Log(level=level, message=message, context=context, service=self.service)
        self._logger.info(json.dumps(log.to_json()))


logger = Logger("app.log", "app")
