import allure
import pytest

from pages.home_page import HomePage
from utilities.data_factory import new_user

NAV_LINKS = [
    ("Products", "/products"),
    ("Cart", "/view_cart"),
    ("Signup / Login", "/login"),
    ("Test Cases", "/test_cases"),
    ("API Testing", "/api_list"),
    ("Contact us", "/contact_us"),
]


@allure.feature("Home Page")
class TestHomePage:

    @pytest.mark.smoke
    @allure.title("Home page opens with the slider and the correct title")
    def test_home_page_loads(self, driver):
        assert HomePage(driver).load().is_loaded()

    @pytest.mark.smoke
    @allure.title("Site logo is displayed")
    def test_logo_is_displayed(self, driver):
        home = HomePage(driver).load()
        assert home.is_visible(home.LOGO)

    @pytest.mark.regression
    @pytest.mark.parametrize("link_text, expected_path", NAV_LINKS, ids=[p for _, p in NAV_LINKS])
    @allure.title("Header link '{link_text}' opens {expected_path}")
    def test_header_navigation(self, driver, link_text, expected_path):
        home = HomePage(driver).load()
        home.go_to(link_text)
        assert expected_path in home.current_url

    @pytest.mark.regression
    @allure.title("Scroll-up arrow brings the user back to the top")
    def test_scroll_up_with_arrow(self, driver):
        home = HomePage(driver).load()
        home.scroll_to_bottom()
        assert home.is_visible(home.SUBSCRIPTION_TITLE)
        home.click(home.SCROLL_UP_ARROW)
        assert home.is_visible(home.HERO_TEXT)

    @pytest.mark.regression
    @allure.title("Scrolling up without the arrow shows the hero text again")
    def test_scroll_up_without_arrow(self, driver):
        home = HomePage(driver).load()
        home.scroll_to_bottom()
        assert home.is_visible(home.SUBSCRIPTION_TITLE)
        home.scroll_to_top()
        assert home.is_visible(home.HERO_TEXT)

    @pytest.mark.regression
    @allure.title("Footer subscription shows a success message")
    def test_subscription_from_home_page(self, driver):
        message = HomePage(driver).load().subscribe(new_user()["email"])
        assert "successfully subscribed" in message.lower()
