from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_checkout_page import CartCheckoutPage


def _login_standard_user(page: Page) -> InventoryPage:
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    return InventoryPage(page)


def test_sort_products_price_low_to_high(page: Page):
    inventory = _login_standard_user(page)
    inventory.sort_by("lohi")

    prices = inventory.get_item_prices()
    assert len(prices) > 0
    assert prices == sorted(prices)


def test_add_multiple_items_to_cart(page: Page):
    inventory = _login_standard_user(page)
    inventory.add_item_to_cart("sauce-labs-backpack")
    inventory.add_item_to_cart("sauce-labs-bike-light")

    assert inventory.get_cart_count() == 2


def test_end_to_end_checkout_flow(page: Page):
    inventory = _login_standard_user(page)
    inventory.add_item_to_cart("sauce-labs-backpack")
    inventory.open_cart()

    checkout = CartCheckoutPage(page)
    checkout.proceed_to_checkout()
    checkout.fill_customer_info("Test", "User", "530001")
    checkout.finish_order()

    assert checkout.get_confirmation_header() == "Thank you for your order!"
