import time
from .logger.logger import logger


class Timer:
    def __init__(self, name: str, highlight: bool = False):
        self.name = name
        self.highlight = highlight
        self.start_time = None
        self.end_time = None

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.end_time = time.perf_counter()
        if self.start_time is not None:
            logger.info(
                "Timer stopped",
                {"name": self.name, "duration": self.end_time - self.start_time},
            )
        else:
            logger.warning("Timer was not started correctly", {"name": self.name})
