import os

class Settings:
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    RESULT_BACKEND = os.getenv("RESULT_BACKEND", "redis://localhost:6379/1")
    PORTAL_BASE_URL = os.getenv("PORTAL_BASE_URL", "")
    REQUESTS_TIMEOUT = int(os.getenv("REQUESTS_TIMEOUT", "20"))

settings = Settings()
LOG_LEVEL = os.getenv("LOG_LEVEL", "DEBUG")
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))