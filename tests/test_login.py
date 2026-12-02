from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in page.url
    assert inventory_page.is_loaded()


def test_locked_out_user_shows_error(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("locked_out_user", "secret_sauce")

    error_text = login_page.get_error_message()
    assert "locked out" in error_text.lower()


def test_invalid_password_shows_error(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "wrong_password")

    error_text = login_page.get_error_message()
    assert "do not match" in error_text.lower()
