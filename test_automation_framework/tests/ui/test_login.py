import pytest
from src.pages.login_page import LoginPage

@pytest.mark.ui
@pytest.mark.smoke
def test_user_can_login(cfg, page):
    login = LoginPage(page)
    login.goto(cfg.BASE_URL)
    login.login(cfg.USER, cfg.PASS)
