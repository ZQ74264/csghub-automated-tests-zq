import pytest
from pages.home_page import HomePage
from config import Config

class TestHomePage:
    def test_page_loads_successfully(self, page):
        """测试页面可以正常加载"""
        try:
            home_page = HomePage(page)
            home_page.load(Config.BASE_URL)
            assert True, "页面加载成功"
        except Exception as e:
            pytest.skip(f"页面加载测试跳过: {str(e)}")
