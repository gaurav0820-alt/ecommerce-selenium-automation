"""BasePage: reusable Selenium actions shared by every page object."""
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utilities.config_reader import ConfigReader
from utilities.logger import get_logger


class BasePage:
    # The practice site shows Google ads and a cookie banner that can cover buttons.
    _REMOVE_ADS_JS = (
        "document.querySelectorAll(\"iframe[id^='aswift'], iframe[id^='google_ads'], "
        "ins.adsbygoogle, #ad_position_box, .fc-consent-root\").forEach(e => e.remove());"
    )
    _CONSENT_BUTTON = (By.CSS_SELECTOR, "button.fc-cta-consent")

    def __init__(self, driver):
        self.driver = driver
        self.timeout = ConfigReader.explicit_wait()
        self.wait = WebDriverWait(driver, self.timeout)
        self.log = get_logger(self.__class__.__name__)

    # ---------- navigation ----------
    def open(self, path: str = "/"):
        url = ConfigReader.base_url().rstrip("/") + "/" + path.lstrip("/")
        self.log.info("Open %s", url)
        self.driver.get(url)
        self.handle_popups()
        return self

    def handle_popups(self):
        """Close the full-page ad (#google_vignette), accept cookies and strip ad frames."""
        if "#google_vignette" in self.driver.current_url:
            self.driver.get(self.driver.current_url.split("#")[0])
        consent = self.driver.find_elements(*self._CONSENT_BUTTON)
        if consent and consent[0].is_displayed():
            consent[0].click()
        self.driver.execute_script(self._REMOVE_ADS_JS)

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    @property
    def title(self) -> str:
        return self.driver.title

    # ---------- element helpers ----------
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator) -> list:
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.log.warning("Click on %s was intercepted, retrying with JavaScript", locator)
            self.driver.execute_script("arguments[0].click();", element)
        self.handle_popups()

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(str(text))

    def select_by_value(self, locator, value):
        Select(self.find(locator)).select_by_value(str(value))

    def select_by_text(self, locator, text):
        Select(self.find(locator)).select_by_visible_text(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def texts(self, locator) -> list[str]:
        return [e.text.strip() for e in self.driver.find_elements(*locator)]

    def is_visible(self, locator, timeout: int | None = None) -> bool:
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def validation_message(self, locator) -> str:
        """Browser (HTML5) validation text, e.g. 'Please fill out this field.'"""
        return self.find(locator).get_attribute("validationMessage")

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_into_view(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", self.find(locator))

    def accept_alert(self):
        self.wait.until(EC.alert_is_present()).accept()
