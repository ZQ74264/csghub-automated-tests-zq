from .base_page import BasePage
from playwright.sync_api import Page

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.nav_logo = "img[alt*='logo'], .logo, [class*='logo']"
        self.nav_links = "nav a, .nav-link"
        self.chat_button = "button:has-text('Chat'), [class*='chat']"
        self.agents_button = "button:has-text('Agents'), [class*='agent']"
        self.settings_button = "button:has-text('Settings'), [class*='setting']"
    
    def load(self, base_url: str):
        self.navigate(base_url)
        self.wait_for_load()
    
    def is_logo_visible(self):
        return self.is_visible(self.nav_logo)
    
    def has_navigation(self):
        return self.page.locator(self.nav_links).count() > 0
    
    def click_chat(self):
        self.click(self.chat_button)
    
    def click_agents(self):
        self.click(self.agents_button)
    
    def click_settings(self):
        self.click(self.settings_button)
