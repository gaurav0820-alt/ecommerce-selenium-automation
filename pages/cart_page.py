from selenium.webdriver.common.by import By

from pages.base_page import BasePage


def _rupees(text: str) -> int:
    """'Rs. 1500' -> 1500"""
    return int("".join(ch for ch in text if ch.isdigit()))


class CartPage(BasePage):
    ROWS = (By.CSS_SELECTOR, "#cart_info_table tbody tr[id^='product-']")
    ROW = "tr#product-{} "
    EMPTY_CART = (By.ID, "empty_cart")
    PROCEED_TO_CHECKOUT = (By.CSS_SELECTOR, "a.check_out")
    REGISTER_LOGIN_IN_MODAL = (By.CSS_SELECTOR, "#checkoutModal a[href='/login']")

    def load(self):
        return self.open("/view_cart")

    def _cell(self, product_id: int, css: str):
        return (By.CSS_SELECTOR, self.ROW.format(product_id) + css)

    def product_ids(self) -> list[int]:
        rows = self.driver.find_elements(*self.ROWS)
        return [int(row.get_attribute("id").split("-")[1]) for row in rows]

    def price(self, product_id: int) -> int:
        return _rupees(self.get_text(self._cell(product_id, ".cart_price p")))

    def quantity(self, product_id: int) -> int:
        return int(self.get_text(self._cell(product_id, ".cart_quantity button")))

    def total(self, product_id: int) -> int:
        return _rupees(self.get_text(self._cell(product_id, ".cart_total_price")))

    def remove(self, product_id: int):
        self.click(self._cell(product_id, "a.cart_quantity_delete"))

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART)

    def proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT)

    def register_login_from_checkout_modal(self):
        self.click(self.REGISTER_LOGIN_IN_MODAL)
