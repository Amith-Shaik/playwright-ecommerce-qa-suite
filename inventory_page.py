from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_list = page.locator(".inventory_list")
        self.sort_dropdown = page.locator("select.product_sort_container")
        self.item_prices = page.locator(".inventory_item_price")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def is_loaded(self) -> bool:
        return self.inventory_list.is_visible()

    def sort_by(self, value: str) -> None:
        self.sort_dropdown.select_option(value)

    def get_item_prices(self) -> list[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in raw_prices]

    def add_item_to_cart(self, item_slug: str) -> None:
        self.page.locator(f"#add-to-cart-{item_slug}").click()

    def get_cart_count(self) -> int:
        return int(self.cart_badge.inner_text())

    def open_cart(self) -> None:
        self.cart_link.click()
