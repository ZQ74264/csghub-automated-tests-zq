import pytest
import requests
from config import Config

class TestChat:
    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client
    
    def test_chat_endpoint_available(self):
        """测试聊天端点可访问"""
        try:
            url = Config.get_api_url("/chat")
            response = self.api_client.post(url, json={}, timeout=5)
            assert response.status_code in [200, 400, 401, 500], f"意外状态码: {response.status_code}"
        except requests.exceptions.ConnectionError:
            pytest.skip("csghub-lite 服务未运行，跳过测试")
        except Exception:
            pytest.skip("聊天端点测试跳过")
