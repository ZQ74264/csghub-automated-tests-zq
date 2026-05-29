import pytest
from playwright.sync_api import sync_playwright
from config import Config

@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright):
    browser_type = getattr(playwright, Config.BROWSER)
    browser = browser_type.launch(headless=Config.HEADLESS)
    yield browser
    browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(Config.DEFAULT_TIMEOUT)
    yield page
    context.close()

@pytest.fixture
def base_url():
    return Config.BASE_URL
