from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SignupPage(BasePage):
    """'Enter Account Information' form shown after the first sign-up step."""

    HEADER = (By.XPATH, "//b[normalize-space()='Enter Account Information']")
    TITLE_MR = (By.ID, "id_gender1")
    TITLE_MRS = (By.ID, "id_gender2")
    PASSWORD = (By.CSS_SELECTOR, "input[data-qa='password']")
    DAY = (By.CSS_SELECTOR, "select[data-qa='days']")
    MONTH = (By.CSS_SELECTOR, "select[data-qa='months']")
    YEAR = (By.CSS_SELECTOR, "select[data-qa='years']")
    NEWSLETTER = (By.ID, "newsletter")
    OFFERS = (By.ID, "optin")
    FIRST_NAME = (By.CSS_SELECTOR, "input[data-qa='first_name']")
    LAST_NAME = (By.CSS_SELECTOR, "input[data-qa='last_name']")
    COMPANY = (By.CSS_SELECTOR, "input[data-qa='company']")
    ADDRESS1 = (By.CSS_SELECTOR, "input[data-qa='address']")
    ADDRESS2 = (By.CSS_SELECTOR, "input[data-qa='address2']")
    COUNTRY = (By.CSS_SELECTOR, "select[data-qa='country']")
    STATE = (By.CSS_SELECTOR, "input[data-qa='state']")
    CITY = (By.CSS_SELECTOR, "input[data-qa='city']")
    ZIPCODE = (By.CSS_SELECTOR, "input[data-qa='zipcode']")
    MOBILE = (By.CSS_SELECTOR, "input[data-qa='mobile_number']")
    CREATE_ACCOUNT = (By.CSS_SELECTOR, "button[data-qa='create-account']")
    ACCOUNT_CREATED = (By.CSS_SELECTOR, "h2[data-qa='account-created']")
    CONTINUE = (By.CSS_SELECTOR, "a[data-qa='continue-button']")

    def is_loaded(self) -> bool:
        return self.is_visible(self.HEADER)

    def fill_account_details(self, user: dict):
        self.click(self.TITLE_MR if user["title"] == "Mr" else self.TITLE_MRS)
        self.type(self.PASSWORD, user["password"])
        self.select_by_value(self.DAY, user["day"])
        self.select_by_value(self.MONTH, user["month"])
        self.select_by_value(self.YEAR, user["year"])
        self.click(self.NEWSLETTER)
        self.click(self.OFFERS)
        self.type(self.FIRST_NAME, user["first_name"])
        self.type(self.LAST_NAME, user["last_name"])
        self.type(self.COMPANY, user["company"])
        self.type(self.ADDRESS1, user["address1"])
        self.type(self.ADDRESS2, user["address2"])
        self.select_by_text(self.COUNTRY, user["country"])
        self.type(self.STATE, user["state"])
        self.type(self.CITY, user["city"])
        self.type(self.ZIPCODE, user["zipcode"])
        self.type(self.MOBILE, user["mobile"])

    def create_account(self) -> bool:
        self.click(self.CREATE_ACCOUNT)
        return self.is_visible(self.ACCOUNT_CREATED)

    def continue_after_creation(self):
        self.click(self.CONTINUE)
