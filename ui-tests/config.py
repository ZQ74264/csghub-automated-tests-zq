import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("CSGCLAW_URL", "http://localhost:8080")
    
    DEFAULT_TIMEOUT = 30000  # milliseconds
    BROWSER = os.getenv("BROWSER", "chromium")  # chromium, firefox, webkit
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
    
    @classmethod
    def get_url(cls, path=""):
        return f"{cls.BASE_URL}{path}"
