import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage, PaymentPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.signup_page import SignupPage
from utilities.data_factory import new_user, payment_details


@allure.feature("Checkout")
class TestCheckout:

    @pytest.mark.e2e
    @pytest.mark.smoke
    @allure.title("Logged-in user places an order end to end")
    def test_place_order_login_before_checkout(self, driver, registered_user):
        LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
        ProductsPage(driver).load().add_to_cart(1, view_cart=True)
        CartPage(driver).proceed_to_checkout()

        checkout = CheckoutPage(driver)
        assert checkout.order_item_count() == 1
        checkout.place_order()
        assert PaymentPage(driver).pay(payment_details(registered_user)), "'Order Placed!' should be shown"

    @pytest.mark.e2e
    @pytest.mark.regression
    @allure.title("Guest registers during checkout and completes the order")
    def test_register_while_checkout(self, driver):
        user = new_user()
        ProductsPage(driver).load().add_to_cart(2, view_cart=True)
        cart = CartPage(driver)
        cart.proceed_to_checkout()
        cart.register_login_from_checkout_modal()

        LoginPage(driver).start_signup(user["name"], user["email"])
        signup = SignupPage(driver)
        signup.fill_account_details(user)
        assert signup.create_account()
        signup.continue_after_creation()

        CartPage(driver).load().proceed_to_checkout()
        CheckoutPage(driver).place_order()
        assert PaymentPage(driver).pay(payment_details(user))
        assert HomePage(driver).delete_account()

    @pytest.mark.regression
    @allure.title("Delivery and billing addresses match the user's details")
    def test_address_details_in_checkout(self, driver, registered_user):
        LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
        ProductsPage(driver).load().add_to_cart(1, view_cart=True)
        CartPage(driver).proceed_to_checkout()

        checkout = CheckoutPage(driver)
        for address in (checkout.delivery_address(), checkout.billing_address()):
            for value in ("first_name", "last_name", "address1", "city", "country"):
                assert registered_user[value] in address, f"{value} missing from address"
