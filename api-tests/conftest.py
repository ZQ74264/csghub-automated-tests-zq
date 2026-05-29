import pytest
import requests
from config import Config

@pytest.fixture(scope="session")
def base_url():
    return Config.BASE_URL

@pytest.fixture(scope="session")
def api_client():
    session = requests.Session()
    session.timeout = Config.DEFAULT_TIMEOUT
    yield session
    session.close()

@pytest.fixture
def test_model():
    return Config.TEST_MODEL
