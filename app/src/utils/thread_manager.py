from threading import Thread, Lock
from typing import Callable, Any, List
from .logger.logger import logger


class ThreadManager:
    _threads: List[Thread] = []
    _lock = Lock()

    @classmethod
    def create_thread(
        cls, func: Callable, name: str | None = None, *args: Any, **kwargs: Any
    ) -> Thread:
        logger.info("Creating thread", {"function": func.__name__, "thread_name": name})

        def wrapper(*a, **k):
            return func(*a, **k)

        thread = Thread(target=wrapper, args=args, kwargs=kwargs, name=name)
        thread.start()
        return thread
