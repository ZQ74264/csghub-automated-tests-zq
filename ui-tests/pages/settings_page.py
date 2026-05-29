from .base_page import BasePage
from playwright.sync_api import Page

class SettingsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.settings_form = "form, [class*='setting']"
        self.save_button = "button:has-text('Save'), button:has-text('保存')"
        self.api_key_input = "input[name*='api'], input[type='password']"
        self.theme_selector = "[class*='theme'], select[name*='theme']"
    
    def is_settings_visible(self):
        return self.is_visible(self.settings_form)
    
    def save_settings(self):
        self.click(self.save_button)
    
    def set_api_key(self, key: str):
        self.fill(self.api_key_input, key)
    
    def select_theme(self, theme: str):
        self.page.select_option(self.theme_selector, theme)
