import allure
import pytest

from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage
from utilities.data_factory import new_user
from utilities.data_readers import read_json

SEARCH_DATA = read_json("search_data.json")
FILTERS = read_json("catalog_filters.json")
PRODUCT_FIELDS = list(ProductDetailPage.FIELDS)


@allure.feature("Products")
class TestProducts:

    @pytest.mark.smoke
    @allure.title("All Products page opens")
    def test_all_products_page(self, driver):
        assert ProductsPage(driver).load().is_loaded()

    @pytest.mark.regression
    @allure.title("Product list is not empty")
    def test_product_list_not_empty(self, driver):
        assert len(ProductsPage(driver).load().product_names()) > 0

    @pytest.mark.regression
    @pytest.mark.parametrize("field", PRODUCT_FIELDS)
    @allure.title("Product detail page shows the {field}")
    def test_product_detail_fields(self, driver, field):
        products = ProductsPage(driver).load()
        products.open_product(1)
        assert ProductDetailPage(driver).is_field_visible(field)

    @pytest.mark.regression
    @pytest.mark.parametrize("data", SEARCH_DATA, ids=[d["case_id"] for d in SEARCH_DATA])
    @allure.title("Search returns matching products (data-driven from JSON)")
    def test_search_product(self, driver, data):
        products = ProductsPage(driver).load()
        products.search(data["keyword"])
        assert products.is_visible(products.SEARCHED_TITLE)
        names = products.product_names()
        assert names, f"No results for '{data['keyword']}'"
        normalised = [name.lower().replace("-", "").replace(" ", "") for name in names]
        assert any(data["keyword"] in name for name in normalised)

    @pytest.mark.regression
    @allure.title("Search with an unknown keyword returns no products")
    def test_search_unknown_keyword(self, driver):
        products = ProductsPage(driver).load()
        products.search("zzqxunknownitem")
        assert products.is_visible(products.SEARCHED_TITLE)
        assert products.product_names() == []

    @pytest.mark.regression
    @pytest.mark.parametrize("item", FILTERS["categories"],
                             ids=[f"{c['category']}-{c['sub_category']}" for c in FILTERS["categories"]])
    @allure.title("Category filter shows the right section")
    def test_filter_by_category(self, driver, item):
        products = ProductsPage(driver).load()
        products.filter_by_category(item["category"], item["sub_category"])
        assert products.section_title().lower() == item["expected_title"].lower()
        assert products.product_names()

    @pytest.mark.regression
    @pytest.mark.parametrize("brand", FILTERS["brands"])
    @allure.title("Brand filter: {brand}")
    def test_filter_by_brand(self, driver, brand):
        products = ProductsPage(driver).load()
        products.filter_by_brand(brand)
        assert products.section_title().lower() == f"brand - {brand} products".lower()
        assert products.product_names()

    @pytest.mark.regression
    @allure.title("User can write a review on a product")
    def test_write_review(self, driver):
        ProductsPage(driver).load().open_product(2)
        user = new_user()
        message = ProductDetailPage(driver).write_review(
            user["name"], user["email"], "Good quality fabric and fast delivery.")
        assert message == "Thank you for your review."
