from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    _INFO = "//div[@class='product-information']"
    FIELDS = {
        "name": (By.XPATH, f"{_INFO}/h2"),
        "category": (By.XPATH, f"{_INFO}/p[contains(normalize-space(), 'Category')]"),
        "price": (By.XPATH, f"{_INFO}/span/span"),
        "availability": (By.XPATH, f"{_INFO}//b[normalize-space()='Availability:']"),
        "condition": (By.XPATH, f"{_INFO}//b[normalize-space()='Condition:']"),
        "brand": (By.XPATH, f"{_INFO}//b[normalize-space()='Brand:']"),
    }
    QUANTITY = (By.ID, "quantity")
    ADD_TO_CART = (By.CSS_SELECTOR, "button.cart")
    VIEW_CART_IN_MODAL = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")
    REVIEW_NAME = (By.ID, "name")
    REVIEW_EMAIL = (By.ID, "email")
    REVIEW_TEXT = (By.ID, "review")
    REVIEW_SUBMIT = (By.ID, "button-review")
    REVIEW_SUCCESS = (By.CSS_SELECTOR, "#review-section .alert-success span")

    def is_field_visible(self, field: str) -> bool:
        return self.is_visible(self.FIELDS[field])

    def add_to_cart(self, quantity: int = 1):
        self.type(self.QUANTITY, quantity)
        self.click(self.ADD_TO_CART)
        self.click(self.VIEW_CART_IN_MODAL)

    def write_review(self, name: str, email: str, review: str) -> str:
        self.type(self.REVIEW_NAME, name)
        self.type(self.REVIEW_EMAIL, email)
        self.type(self.REVIEW_TEXT, review)
        self.click(self.REVIEW_SUBMIT)
        return self.get_text(self.REVIEW_SUCCESS)
