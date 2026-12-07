from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    SLIDER = (By.ID, "slider-carousel")
    LOGO = (By.CSS_SELECTOR, "div.logo img")
    NAV_LINK = "//ul[contains(@class,'navbar-nav')]//a[contains(normalize-space(.), '{}')]"
    LOGGED_IN_AS = (By.XPATH, "//a[contains(normalize-space(.), 'Logged in as')]")
    LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    DELETE_ACCOUNT = (By.CSS_SELECTOR, "a[href='/delete_account']")
    ACCOUNT_DELETED = (By.CSS_SELECTOR, "h2[data-qa='account-deleted']")
    CONTINUE = (By.CSS_SELECTOR, "a[data-qa='continue-button']")
    SUBSCRIPTION_TITLE = (By.XPATH, "//h2[normalize-space()='Subscription']")
    SUBSCRIBE_EMAIL = (By.ID, "susbscribe_email")  # the id is misspelled on the site itself
    SUBSCRIBE_BUTTON = (By.ID, "subscribe")
    SUBSCRIBE_SUCCESS = (By.ID, "success-subscribe")
    SCROLL_UP_ARROW = (By.ID, "scrollUp")
    # the slider has 3 slides with the same heading; only the active one is visible
    HERO_TEXT = (By.XPATH, "//div[contains(@class,'item') and contains(@class,'active')]"
                           "//h2[contains(normalize-space(), 'Full-Fledged practice website')]")
    RECOMMENDED_TITLE = (By.XPATH, "//h2[normalize-space()='recommended items']")
    RECOMMENDED_ADD = (By.CSS_SELECTOR, "#recommended-item-carousel .item.active a.add-to-cart")
    VIEW_CART_IN_MODAL = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")

    def load(self):
        return self.open("/")

    def is_loaded(self) -> bool:
        return self.is_visible(self.SLIDER) and "Automation Exercise" in self.title

    def go_to(self, link_text: str):
        self.click((By.XPATH, self.NAV_LINK.format(link_text)))

    def logged_in_user(self) -> str:
        return self.get_text(self.LOGGED_IN_AS).replace("Logged in as", "").strip()

    def is_logged_in(self) -> bool:
        return self.is_visible(self.LOGGED_IN_AS, timeout=5)

    def logout(self):
        self.click(self.LOGOUT)

    def delete_account(self) -> bool:
        self.click(self.DELETE_ACCOUNT)
        deleted = self.is_visible(self.ACCOUNT_DELETED)
        if deleted:
            self.click(self.CONTINUE)
        return deleted

    def subscribe(self, email: str) -> str:
        self.scroll_to_bottom()
        self.type(self.SUBSCRIBE_EMAIL, email)
        self.click(self.SUBSCRIBE_BUTTON)
        return self.get_text(self.SUBSCRIBE_SUCCESS)

    def add_first_recommended_item(self):
        self.scroll_into_view(self.RECOMMENDED_TITLE)
        self.click(self.RECOMMENDED_ADD)
        self.click(self.VIEW_CART_IN_MODAL)
