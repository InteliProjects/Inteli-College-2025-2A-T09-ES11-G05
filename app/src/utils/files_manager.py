import os
import shutil
from .logger.logger import logger


class FilesManager:
    @staticmethod
    def remove_directory(dir_path: str):
        logger.info("Removing directory", {"dir_path": dir_path})
        if os.path.exists(dir_path):
            shutil.rmtree(dir_path)
            logger.info("Directory removed", {"dir_path": dir_path})

    @staticmethod
    def remove_file(file_path: str):
        logger.info("Removing file", {"file_path": file_path})
        if os.path.exists(file_path):
            os.remove(file_path)
            logger.info("File removed", {"file_path": file_path})

    @staticmethod
    def create_directory(dir_path: str, exist_ok: bool = True):
        os.makedirs(dir_path, exist_ok=exist_ok)
        logger.info("Directory created", {"dir_path": dir_path, "exist_ok": exist_ok})

    @staticmethod
    def clean_directory(dir_path: str):
        logger.info("Cleaning directory", {"dir_path": dir_path})
        if os.path.exists(dir_path):
            for filename in os.listdir(dir_path):
                file_path = os.path.join(dir_path, filename)
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.remove(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            logger.info("Directory cleaned", {"dir_path": dir_path})
        else:
            logger.info("Directory does not exist", {"dir_path": dir_path})
