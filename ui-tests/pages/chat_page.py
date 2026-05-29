from .base_page import BasePage
from playwright.sync_api import Page

class ChatPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.message_input = "textarea, input[type='text'], [class*='input']"
        self.send_button = "button:has-text('Send'), button:has-text('发送'), [type='submit']"
        self.message_list = "[class*='message'], [class*='chat']"
        self.model_selector = "select, [class*='model']"
    
    def send_message(self, text: str):
        self.fill(self.message_input, text)
        self.click(self.send_button)
    
    def get_messages(self):
        return self.page.locator(self.message_list).all_text_contents()
    
    def wait_for_response(self, timeout: int = 10000):
        self.page.wait_for_selector(self.message_list, timeout=timeout)
    
    def select_model(self, model_name: str):
        self.page.select_option(self.model_selector, model_name)
