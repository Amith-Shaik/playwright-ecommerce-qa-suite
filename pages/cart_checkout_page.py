from playwright.sync_api import Page


class CartCheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_button = page.locator("#checkout")
        self.first_name_input = page.locator("#first-name")
        self.last_name_input = page.locator("#last-name")
        self.postal_code_input = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.confirmation_header = page.locator(".complete-header")

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_order(self) -> None:
        self.finish_button.click()

    def get_confirmation_header(self) -> str:
        return self.confirmation_header.inner_text()
