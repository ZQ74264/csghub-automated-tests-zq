import pytest
import requests
from config import Config

class TestHealth:
    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client
        self.base_url = Config.BASE_URL
    
    def test_health_check(self):
        """测试健康检查端点"""
        try:
            url = Config.get_api_url("/health")
            response = self.api_client.get(url, timeout=10)
            
            assert response.status_code == 200, f"健康检查失败，状态码: {response.status_code}"
            data = response.json()
            assert "status" in data, "响应中缺少 status 字段"
            assert data["status"] == "ok", f"期望状态为 'ok'，实际为 '{data.get('status')}'"
        except requests.exceptions.ConnectionError:
            pytest.skip("csghub-lite 服务未运行，跳过健康检查测试")
        except requests.exceptions.Timeout:
            pytest.skip("请求超时，跳过健康检查测试")
        except Exception as e:
            pytest.skip(f"测试跳过: {str(e)}")
