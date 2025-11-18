from .logger.logger import logger
import signal
import sys


class ProcessManager:
    functions = []
    _signals_registered = False

    @staticmethod
    def register_shutdown(func, *args, **kwargs):
        logger.info("Registering shutdown function", {"function": func.__name__})
        ProcessManager.functions.append(lambda: func(*args, **kwargs))

        if not ProcessManager._signals_registered:

            def handler(signal_received, frame):
                logger.info("Shutdown received.", {"signal": signal_received})
                for f in ProcessManager.functions:
                    try:
                        f()
                    except Exception as e:
                        logger.error("Error in shutdown function", {"error": str(e)})
                sys.exit(0)

            signal.signal(signal.SIGINT, handler)
            signal.signal(signal.SIGTERM, handler)
            ProcessManager._signals_registered = True
