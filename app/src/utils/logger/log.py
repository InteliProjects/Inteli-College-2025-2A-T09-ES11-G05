import time


class Log:
    def __init__(
        self, level: str, message: str, service: str, context: dict | None = None
    ):
        self.level = level
        self.timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        self.service = service
        self.message = message
        self.context = context

    def to_json(self) -> dict:
        log_dict = self.__dict__.copy()
        if self.context is None:
            log_dict.pop("context")
        return log_dict
