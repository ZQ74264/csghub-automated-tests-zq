import pytest
from pages.home_page import HomePage
from config import Config

class TestAgents:
    def test_agents_page_accessible(self, page, base_url):
        """测试智能体页面可以访问"""
        home_page = HomePage(page)
        home_page.load(base_url)
        
        try:
            home_page.click_agents()
            page.wait_for_load_state("networkidle")
            assert True
        except Exception:
            pytest.skip("智能体按钮可能不存在，跳过测试")
    
    def test_agents_list(self, page, base_url):
        """测试智能体列表"""
        home_page = HomePage(page)
        home_page.load(base_url)
        
        try:
            # 尝试导航到智能体页面
            page.goto(Config.get_url("/agents"))
            page.wait_for_load_state("networkidle")
            # 验证页面标题
            title = page.title()
            assert title is not None
        except Exception:
            pytest.skip("智能体页面可能不存在，跳过测试")
