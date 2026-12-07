import allure
import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utilities.data_readers import read_excel

INVALID_LOGINS = read_excel("login_data.xlsx", "invalid_login")


@allure.feature("Login")
class TestLogin:

    @pytest.mark.smoke
    @allure.title("User can log in with valid credentials")
    def test_login_with_valid_credentials(self, driver, registered_user):
        LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
        assert HomePage(driver).logged_in_user() == registered_user["name"]

    @pytest.mark.regression
    @allure.title("User can log out and lands on the login page")
    def test_logout(self, driver, registered_user):
        LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
        HomePage(driver).logout()
        assert LoginPage(driver).is_loaded()

    @pytest.mark.regression
    @pytest.mark.parametrize("row", INVALID_LOGINS, ids=[r["case_id"] for r in INVALID_LOGINS])
    @allure.title("Invalid login is rejected (data-driven from Excel)")
    def test_login_with_invalid_credentials(self, driver, row):
        page = LoginPage(driver).load()
        page.login(row["email"], row["password"])
        assert page.login_error() == row["expected_error"]

    @pytest.mark.regression
    @pytest.mark.parametrize("empty_field", ["email", "password"])
    @allure.title("Login form blocks submission when {empty_field} is empty")
    def test_login_required_fields(self, driver, empty_field):
        page = LoginPage(driver).load()
        email = "" if empty_field == "email" else "someone@qa-testmail.com"
        password = "" if empty_field == "password" else "Secret@123"
        page.login(email, password)
        locator = page.LOGIN_EMAIL if empty_field == "email" else page.LOGIN_PASSWORD
        assert page.validation_message(locator), "Browser validation message should be shown"
        assert page.is_loaded()

    @pytest.mark.api
    @pytest.mark.regression
    @allure.title("verifyLogin API confirms the account exists")
    def test_verify_login_api(self, api, registered_user):
        response = api.verify_login(registered_user["email"], registered_user["password"])
        assert response["responseCode"] == 200
        assert response["message"] == "User exists!"
