from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    ALL_PRODUCTS_TITLE = (By.XPATH, "//h2[normalize-space()='All Products']")
    SEARCHED_TITLE = (By.XPATH, "//h2[normalize-space()='Searched Products']")
    SECTION_TITLE = (By.CSS_SELECTOR, ".features_items h2.title")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    VIEW_PRODUCT = "a[href='/product_details/{}']"
    ADD_TO_CART = ".productinfo a.add-to-cart[data-product-id='{}']"
    FIRST_ADD_TO_CART = (By.CSS_SELECTOR, ".features_items .productinfo a.add-to-cart")
    CART_MODAL = (By.CSS_SELECTOR, "#cartModal .modal-content")
    CONTINUE_SHOPPING = (By.CSS_SELECTOR, "#cartModal button.close-modal")
    VIEW_CART_IN_MODAL = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")
    CATEGORY_PANEL = (By.ID, "accordian")
    CATEGORY = "//div[@id='accordian']//a[normalize-space()='{}']"
    SUB_CATEGORY = "//div[@id='{}']//a[normalize-space()='{}']"
    BRANDS_PANEL = (By.CSS_SELECTOR, ".brands_products")
    BRAND = "//div[@class='brands-name']//a[contains(@href, '/brand_products/{}')]"

    def load(self):
        return self.open("/products")

    def is_loaded(self) -> bool:
        return self.is_visible(self.ALL_PRODUCTS_TITLE)

    def product_names(self) -> list[str]:
        return self.texts(self.PRODUCT_NAMES)

    def search(self, keyword: str):
        self.type(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def open_product(self, product_id: int):
        self.click((By.CSS_SELECTOR, self.VIEW_PRODUCT.format(product_id)))

    def add_to_cart(self, product_id: int, view_cart: bool = False):
        self.click((By.CSS_SELECTOR, self.ADD_TO_CART.format(product_id)))
        self._close_modal(view_cart)

    def add_first_result_to_cart(self, view_cart: bool = True):
        self.click(self.FIRST_ADD_TO_CART)
        self._close_modal(view_cart)

    def _close_modal(self, view_cart: bool):
        self.find(self.CART_MODAL)
        self.click(self.VIEW_CART_IN_MODAL if view_cart else self.CONTINUE_SHOPPING)

    def filter_by_category(self, category: str, sub_category: str):
        self.click((By.XPATH, self.CATEGORY.format(category)))
        self.click((By.XPATH, self.SUB_CATEGORY.format(category, sub_category)))

    def filter_by_brand(self, brand: str):
        self.click((By.XPATH, self.BRAND.format(brand)))

    def section_title(self) -> str:
        return self.get_text(self.SECTION_TITLE)
