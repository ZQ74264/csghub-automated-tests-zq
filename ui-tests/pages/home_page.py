from .base_page import BasePage
from playwright.sync_api import Page

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
    
    def load(self, base_url: str):
        """加载首页"""
        self.navigate(base_url)
        self.wait_for_load()
