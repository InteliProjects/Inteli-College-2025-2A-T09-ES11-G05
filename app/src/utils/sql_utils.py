class SQLUtils:
    @staticmethod
    def escape(string: str) -> str:
        return string.replace("'", "''")
