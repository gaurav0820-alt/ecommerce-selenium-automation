from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    DELIVERY_ADDRESS = (By.ID, "address_delivery")
    BILLING_ADDRESS = (By.ID, "address_invoice")
    ORDER_ROWS = (By.CSS_SELECTOR, "#cart_info tbody tr[id^='product-']")
    COMMENT = (By.CSS_SELECTOR, "textarea[name='message']")
    PLACE_ORDER = (By.CSS_SELECTOR, "a[href='/payment']")

    def delivery_address(self) -> str:
        return self.get_text(self.DELIVERY_ADDRESS)

    def billing_address(self) -> str:
        return self.get_text(self.BILLING_ADDRESS)

    def order_item_count(self) -> int:
        return len(self.find_all(self.ORDER_ROWS))

    def place_order(self, comment: str = "Please deliver between 10 AM and 6 PM."):
        self.type(self.COMMENT, comment)
        self.click(self.PLACE_ORDER)


class PaymentPage(BasePage):
    NAME_ON_CARD = (By.CSS_SELECTOR, "input[data-qa='name-on-card']")
    CARD_NUMBER = (By.CSS_SELECTOR, "input[data-qa='card-number']")
    CVC = (By.CSS_SELECTOR, "input[data-qa='cvc']")
    EXPIRY_MONTH = (By.CSS_SELECTOR, "input[data-qa='expiry-month']")
    EXPIRY_YEAR = (By.CSS_SELECTOR, "input[data-qa='expiry-year']")
    PAY_BUTTON = (By.CSS_SELECTOR, "button[data-qa='pay-button']")
    ORDER_PLACED = (By.CSS_SELECTOR, "h2[data-qa='order-placed']")

    def pay(self, card: dict) -> bool:
        self.type(self.NAME_ON_CARD, card["name_on_card"])
        self.type(self.CARD_NUMBER, card["card_number"])
        self.type(self.CVC, card["cvc"])
        self.type(self.EXPIRY_MONTH, card["expiry_month"])
        self.type(self.EXPIRY_YEAR, card["expiry_year"])
        self.click(self.PAY_BUTTON)
        return self.is_visible(self.ORDER_PLACED)
