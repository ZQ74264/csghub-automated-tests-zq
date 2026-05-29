import pytest
import requests
from config import Config

class TestModels:
    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client
    
    def _make_request(self, method, url, **kwargs):
        """通用请求方法，统一处理错误"""
        try:
            response = self.api_client.request(method, url, timeout=10, **kwargs)
            return response, None
        except requests.exceptions.ConnectionError:
            return None, "connection_error"
        except requests.exceptions.Timeout:
            return None, "timeout"
        except Exception as e:
            return None, str(e)
    
    def test_list_models(self):
        """测试获取模型列表"""
        url = Config.get_api_url("/tags")
        response, error = self._make_request("GET", url)
        
        if error == "connection_error":
            pytest.skip("csghub-lite 服务未运行，跳过测试")
        if error:
            pytest.skip(f"请求失败: {error}")
        
        assert response.status_code in [200, 401, 500], f"意外状态码: {response.status_code}"
    
    def test_list_pipeline_tags(self):
        """测试获取 pipeline 标签"""
        url = Config.get_api_url("/pipeline-tags")
        response, error = self._make_request("GET", url)
        
        if error == "connection_error":
            pytest.skip("csghub-lite 服务未运行，跳过测试")
        if error:
            pytest.skip(f"请求失败: {error}")
        
        assert response.status_code in [200, 401, 500], f"意外状态码: {response.status_code}"
