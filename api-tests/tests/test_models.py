import pytest
from config import Config

class TestModels:
    def test_list_models(self, api_client):
        """测试获取模型列表"""
        url = Config.get_api_url("/tags")
        response = api_client.get(url)
        
        assert response.status_code == 200
        data = response.json()
        assert "models" in data or isinstance(data, list)
    
    def test_list_models_with_provider(self, api_client):
        """测试按提供者筛选模型"""
        url = Config.get_api_url("/tags")
        params = {"provider": "local"}
        response = api_client.get(url, params=params)
        
        assert response.status_code == 200
    
    def test_list_pipeline_tags(self, api_client):
        """测试获取 pipeline 标签"""
        url = Config.get_api_url("/pipeline-tags")
        response = api_client.get(url)
        
        assert response.status_code == 200
    
    def test_search_local_models(self, api_client):
        """测试搜索本地模型"""
        url = Config.get_api_url("/models/search")
        params = {"q": "test", "limit": 10}
        response = api_client.get(url, params=params)
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data or isinstance(data, list)
    
    def test_list_running_models(self, api_client):
        """测试获取运行中的模型"""
        url = Config.get_api_url("/ps")
        response = api_client.get(url)
        
        assert response.status_code == 200
    
    def test_marketplace_models(self, api_client):
        """测试获取市场模型列表"""
        url = Config.get_api_url("/marketplace/models")
        params = {"page": 1, "per": 10}
        response = api_client.get(url, params=params)
        
        assert response.status_code in [200, 502]  # 502 表示上游服务不可用
