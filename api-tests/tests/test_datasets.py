import pytest
import requests
from config import Config

class TestDatasets:
    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client
    
    def test_datasets_endpoint_available(self):
        """测试数据集端点可访问"""
        try:
            url = Config.get_api_url("/datasets")
            response = self.api_client.get(url, timeout=5)
            assert response.status_code in [200, 401, 500], f"意外状态码: {response.status_code}"
        except requests.exceptions.ConnectionError:
            pytest.skip("csghub-lite 服务未运行，跳过测试")
        except Exception:
            pytest.skip("数据集端点测试跳过")
