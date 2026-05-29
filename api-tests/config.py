import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = os.getenv("CSGHUB_LITE_URL", "http://localhost:11435")
    API_PREFIX = "/api"
    V1_PREFIX = "/v1"
    
    DEFAULT_TIMEOUT = 30
    TEST_MODEL = os.getenv("TEST_MODEL", "Qwen/Qwen3-0.6B-GGUF")
    
    @classmethod
    def get_api_url(cls, endpoint):
        return f"{cls.BASE_URL}{cls.API_PREFIX}{endpoint}"
    
    @classmethod
    def get_v1_url(cls, endpoint):
        return f"{cls.BASE_URL}{cls.V1_PREFIX}{endpoint}"
