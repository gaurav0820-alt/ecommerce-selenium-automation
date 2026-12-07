"""Shared fixtures: browser setup, API-created test users, screenshots on failure."""
import re
from datetime import datetime
from pathlib import Path

import allure
import pytest
from selenium import webdriver

from utilities.api_client import AutomationExerciseAPI
from utilities.config_reader import ConfigReader
from utilities.data_factory import new_user

ROOT = Path(__file__).parent
SCREENSHOT_DIR = ROOT / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--browser", default=ConfigReader.browser(),
                     choices=["chrome", "firefox", "edge"], help="Browser to run the tests in")
    parser.addoption("--headless", action="store_true", default=ConfigReader.headless(),
                     help="Run the browser without a visible window")


def _create_driver(browser: str, headless: bool):
    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)
    else:
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        for arg in ("--window-size=1920,1080", "--disable-notifications",
                    "--no-sandbox", "--disable-dev-shm-usage"):
            options.add_argument(arg)
        driver = webdriver.Chrome(options=options)  # Selenium Manager downloads the driver
    driver.set_page_load_timeout(ConfigReader.page_load_timeout())
    if not headless:
        driver.maximize_window()
    return driver


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    drv = _create_driver(browser, request.config.getoption("--headless"))
    yield drv
    drv.quit()


@pytest.fixture
def api():
    return AutomationExerciseAPI()


@pytest.fixture
def registered_user(api):
    """Create a fresh account through the API, hand it to the test, then delete it."""
    user = new_user()
    response = api.create_account(user)
    assert response["responseCode"] == 201, f"Could not create test user: {response}"
    yield user
    api.delete_account(user["email"], user["password"])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot and attach it to the Allure report when a UI test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            safe_name = re.sub(r"[^\w.-]", "_", item.name)
            path = SCREENSHOT_DIR / f"{safe_name}_{datetime.now():%Y%m%d_%H%M%S}.png"
            drv.save_screenshot(str(path))
            allure.attach.file(str(path), name=item.name, attachment_type=allure.attachment_type.PNG)


def pytest_sessionfinish(session):
    """Write environment details shown on the Allure report overview page."""
    results_dir = session.config.getoption("--alluredir", default=None)
    if results_dir:
        Path(results_dir).mkdir(parents=True, exist_ok=True)
        (Path(results_dir) / "environment.properties").write_text(
            f"Browser={session.config.getoption('--browser')}\n"
            f"Headless={session.config.getoption('--headless')}\n"
            f"Base.URL={ConfigReader.base_url()}\n"
        )
