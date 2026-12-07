import allure
import pytest

from pages.cart_page import CartPage
from pages.contact_page import ContactPage, TestCasesPage
from pages.home_page import HomePage
from utilities.data_factory import new_user


@allure.feature("Contact and Static Pages")
class TestContactAndPages:

    @pytest.mark.regression
    @allure.title("Contact Us form with file upload is submitted successfully")
    def test_contact_us_form(self, driver, tmp_path):
        attachment = tmp_path / "order_issue.txt"
        attachment.write_text("Order #1024 arrived with a missing item.")
        user = new_user()
        message = ContactPage(driver).load().submit_form(
            user["name"], user["email"], "Missing item", "Please help with my order.", attachment)
        assert message == "Success! Your details have been submitted successfully."

    @pytest.mark.regression
    @allure.title("Test Cases page opens from the header")
    def test_test_cases_page(self, driver):
        HomePage(driver).load().go_to("Test Cases")
        assert TestCasesPage(driver).is_loaded()

    @pytest.mark.regression
    @allure.title("Subscription works from the cart page footer")
    def test_subscription_from_cart_page(self, driver):
        CartPage(driver).load()
        message = HomePage(driver).subscribe(new_user()["email"])
        assert "successfully subscribed" in message.lower()
