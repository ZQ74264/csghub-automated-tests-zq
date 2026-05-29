import pytest
from config import Config

class TestDatasets:
    def test_list_datasets(self, api_client):
        """测试获取数据集列表"""
        url = Config.get_api_url("/datasets")
        response = api_client.get(url)
        
        assert response.status_code == 200
    
    def test_search_datasets(self, api_client):
        """测试搜索数据集"""
        url = Config.get_api_url("/datasets/search")
        params = {"q": "test", "limit": 10}
        response = api_client.get(url, params=params)
        
        assert response.status_code == 200
    
    def test_marketplace_datasets(self, api_client):
        """测试获取市场数据集列表"""
        url = Config.get_api_url("/marketplace/datasets")
        params = {"page": 1, "per": 10}
        response = api_client.get(url, params=params)
        
        assert response.status_code in [200, 502]
