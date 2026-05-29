import pytest
import requests
from config import Config

class TestHealth:
    def test_health_check(self, api_client):
        """测试健康检查端点"""
        url = Config.get_api_url("/health")
        response = api_client.get(url)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "ok"
    
    def test_health_endpoint_availability(self, api_client):
        """测试健康端点可用性"""
        url = Config.get_api_url("/health")
        try:
            response = api_client.get(url, timeout=5)
            assert response.status_code == 200
        except requests.exceptions.ConnectionError:
            pytest.skip("csghub-lite 服务未运行，跳过测试")
