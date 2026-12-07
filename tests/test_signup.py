import allure
import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utilities.data_factory import new_user

SIGNUP_VALIDATION = [
    ("", "valid.user@qa-testmail.com", "name"),
    ("QA User", "", "email"),
    ("QA User", "invalid-email-format", "email"),
]


@allure.feature("Sign Up")
class TestSignup:

    @pytest.mark.smoke
    @pytest.mark.e2e
    @allure.title("New user can register, is logged in, and can delete the account")
    def test_register_new_user(self, driver):
        user = new_user()
        login = LoginPage(driver).load()
        assert login.is_visible(login.SIGNUP_HEADER)
        login.start_signup(user["name"], user["email"])

        signup = SignupPage(driver)
        assert signup.is_loaded()
        signup.fill_account_details(user)
        assert signup.create_account(), "'Account Created!' should be shown"
        signup.continue_after_creation()

        home = HomePage(driver)
        assert home.logged_in_user() == user["name"]
        assert home.delete_account(), "'Account Deleted!' should be shown"

    @pytest.mark.regression
    @allure.title("Sign-up with an already registered email shows an error")
    def test_signup_with_existing_email(self, driver, registered_user):
        page = LoginPage(driver).load()
        page.start_signup("Another User", registered_user["email"])
        assert page.signup_error() == "Email Address already exist!"

    @pytest.mark.regression
    @pytest.mark.parametrize("name, email, invalid_field", SIGNUP_VALIDATION,
                             ids=["empty-name", "empty-email", "invalid-email"])
    @allure.title("Sign-up form validation: {invalid_field}")
    def test_signup_form_validation(self, driver, name, email, invalid_field):
        page = LoginPage(driver).load()
        page.start_signup(name, email)
        locator = page.SIGNUP_NAME if invalid_field == "name" else page.SIGNUP_EMAIL
        assert page.validation_message(locator)
        assert "/login" in page.current_url
