import allure
import pytest

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage


@allure.feature("Cart")
class TestCart:

    @pytest.mark.smoke
    @allure.title("Two products added to the cart show correct price, quantity and total")
    def test_add_two_products(self, driver):
        products = ProductsPage(driver).load()
        products.add_to_cart(1)
        products.add_to_cart(2, view_cart=True)
        cart = CartPage(driver)
        assert sorted(cart.product_ids()) == [1, 2]
        for product_id in (1, 2):
            assert cart.quantity(product_id) == 1
            assert cart.total(product_id) == cart.price(product_id) * cart.quantity(product_id)

    @pytest.mark.regression
    @allure.title("Quantity chosen on the product page is kept in the cart")
    def test_product_quantity_in_cart(self, driver):
        ProductsPage(driver).load().open_product(1)
        ProductDetailPage(driver).add_to_cart(quantity=4)
        cart = CartPage(driver)
        assert cart.quantity(1) == 4
        assert cart.total(1) == cart.price(1) * 4

    @pytest.mark.regression
    @allure.title("Removing the only product empties the cart")
    def test_remove_product_from_cart(self, driver):
        ProductsPage(driver).load().add_to_cart(1, view_cart=True)
        cart = CartPage(driver)
        cart.remove(1)
        assert cart.is_empty()

    @pytest.mark.regression
    @allure.title("A fresh session starts with an empty cart")
    def test_empty_cart_message(self, driver):
        assert CartPage(driver).load().is_empty()

    @pytest.mark.regression
    @allure.title("Recommended item on the home page can be added to the cart")
    def test_add_recommended_item(self, driver):
        HomePage(driver).load().add_first_recommended_item()
        assert CartPage(driver).product_ids()

    @pytest.mark.regression
    @allure.title("Product from search results can be added to the cart")
    def test_add_product_from_search_results(self, driver):
        products = ProductsPage(driver).load()
        products.search("jeans")
        products.add_first_result_to_cart(view_cart=True)
        assert len(CartPage(driver).product_ids()) == 1

    @pytest.mark.regression
    @allure.title("Cart items are kept after the user logs in")
    def test_cart_kept_after_login(self, driver, registered_user):
        ProductsPage(driver).load().add_to_cart(1)
        LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
        assert 1 in CartPage(driver).load().product_ids()
