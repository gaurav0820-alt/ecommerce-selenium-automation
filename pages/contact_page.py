from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ContactPage(BasePage):
    HEADER = (By.XPATH, "//h2[normalize-space()='Get In Touch']")
    NAME = (By.CSS_SELECTOR, "input[data-qa='name']")
    EMAIL = (By.CSS_SELECTOR, "input[data-qa='email']")
    SUBJECT = (By.CSS_SELECTOR, "input[data-qa='subject']")
    MESSAGE = (By.CSS_SELECTOR, "textarea[data-qa='message']")
    UPLOAD = (By.CSS_SELECTOR, "input[name='upload_file']")
    SUBMIT = (By.CSS_SELECTOR, "input[data-qa='submit-button']")
    SUCCESS = (By.CSS_SELECTOR, ".contact-form .status.alert-success")

    def load(self):
        return self.open("/contact_us")

    def submit_form(self, name, email, subject, message, file_path) -> str:
        self.type(self.NAME, name)
        self.type(self.EMAIL, email)
        self.type(self.SUBJECT, subject)
        self.type(self.MESSAGE, message)
        self.driver.find_element(*self.UPLOAD).send_keys(str(file_path))
        self.click(self.SUBMIT)
        self.accept_alert()  # the site asks "Press OK to proceed!"
        return self.get_text(self.SUCCESS)


class TestCasesPage(BasePage):
    __test__ = False  # tell pytest this page object is not a test class
    HEADER = (By.XPATH, "//b[normalize-space()='Test Cases']")

    def is_loaded(self) -> bool:
        return self.is_visible(self.HEADER) and "/test_cases" in self.current_url
