import pytest
from playwright.sync_api import sync_playwright
from src.utils.config import Config
from src.api.auth_client import AuthClient

@pytest.fixture(scope="session")
def cfg():
    return Config

@pytest.fixture(scope="session")
def api_auth(cfg):
    client = AuthClient(cfg.API_URL)
    client.login(cfg.USER, cfg.PASS)
    yield client
    client.client.close()

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture()
def page(browser):
    ctx = browser.new_context()
    page = ctx.new_page()
    yield page
    ctx.close()
