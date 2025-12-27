import os

TABLE_NAME = os.getenv("TABLE_NAME", "UrlShortenerTable")
DEFAULT_EXPIRY_DAYS = int(os.getenv("DEFAULT_EXPIRY_DAYS", "30"))
