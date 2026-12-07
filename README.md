# E-Commerce Web Automation Framework

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![PyTest](https://img.shields.io/badge/PyTest-8-0A9EDC?logo=pytest&logoColor=white)
![Allure](https://img.shields.io/badge/Report-Allure-orange)
![Jenkins](https://img.shields.io/badge/CI-Jenkins-D24939?logo=jenkins&logoColor=white)

UI test automation framework for an online shopping website, built with **Python, Selenium WebDriver and PyTest** using the **Page Object Model**.
It covers sign-up, login, product search and filters, cart and the full checkout flow on [AutomationExercise](https://automationexercise.com), a public practice e-commerce site.

📑 **Project slides:** [docs/Project_Slides.pdf](docs/Project_Slides.pdf)

---

## Highlights

| | |
|---|---|
| **62 automated test cases** | across 7 features, tagged `smoke`, `regression`, `e2e` and `api` |
| **Page Object Model** | one class per page; locators in one place |
| **Data-driven** | invalid logins from Excel (openpyxl); search keywords, categories and brands from JSON |
| **API-assisted test data** | a REST call creates a fresh user before a test and deletes it afterwards |
| **Cross-browser and parallel** | Chrome, Firefox, Edge; headless mode; `pytest-xdist` |
| **Reports** | Allure + self-contained HTML report, screenshot on every failure, log file |
| **CI** | Jenkins pipeline (nightly, parameterised) and a GitHub Actions workflow |

## Tech stack

| Area | Tools |
|---|---|
| Language | Python 3.10+ |
| UI automation | Selenium WebDriver 4 (Selenium Manager handles drivers) |
| Test runner | PyTest, pytest-xdist, pytest-html |
| Test data | openpyxl (Excel), JSON, Faker |
| API | requests |
| Reporting | Allure, pytest-html, logging |
| CI/CD | Jenkins, GitHub Actions, Git |

## Framework architecture

```mermaid
flowchart TB
    T["Tests<br/>tests/*.py"] --> P["Page Objects<br/>pages/*.py"]
    P --> B["BasePage<br/>waits · clicks · pop-up handling"]
    B --> W["Selenium WebDriver"]
    W --> BR["Chrome / Firefox / Edge"]
    C["conftest.py<br/>driver · api · registered_user · screenshots"] -.-> T
    D["testdata/<br/>Excel · JSON · Faker"] -.-> T
    U["utilities/<br/>config · logger · API client"] -.-> T
    T -.-> R["reports/<br/>Allure · HTML · screenshots"]
```

## Project structure

```
ecommerce-selenium-automation/
├── config/config.ini            # URL, browser, timeouts
├── pages/                       # Page Object Model
│   ├── base_page.py             # shared waits/actions + ad & cookie handling
│   ├── home_page.py   login_page.py   signup_page.py
│   ├── products_page.py   product_detail_page.py
│   ├── cart_page.py   checkout_page.py   contact_page.py
├── tests/                       # 62 test cases
│   ├── test_home.py   test_login.py   test_signup.py
│   ├── test_products.py   test_cart.py   test_checkout.py
│   └── test_contact_and_pages.py
├── testdata/                    # login_data.xlsx, search_data.json, catalog_filters.json
├── utilities/                   # config_reader, logger, data_readers, data_factory, api_client
├── tools/generate_charts.py     # rebuilds the charts below from the test suite
├── docs/                        # Project_Slides.pdf + charts
├── conftest.py   pytest.ini   requirements.txt
├── Jenkinsfile
└── .github/workflows/ui-tests.yml
```

## Test coverage

![Automated tests by feature](docs/charts/tests_by_feature.png)

![Tests per suite tag](docs/charts/tests_by_suite.png)

| Feature | What is checked |
|---|---|
| Home page | page load, logo, 6 header links, scroll-up arrow, footer subscription |
| Login | valid login, logout, 5 invalid logins from Excel (incl. SQL-injection input), required-field validation, verifyLogin API |
| Sign up | full registration + account deletion, existing email, form validation |
| Products | all products, 6 product-detail fields, 5 searches from JSON, unknown search, 4 category and 4 brand filters, product review |
| Cart | two products (price × quantity = total), quantity 4, remove item, empty cart, recommended item, search result, cart kept after login |
| Checkout | order as logged-in user, register during checkout, delivery and billing address check |
| Contact / pages | contact form with file upload and alert, Test Cases page, subscription from cart page |

## How to run

```bash
git clone https://github.com/gaurav0820-alt/ecommerce-selenium-automation.git
cd ecommerce-selenium-automation
python -m venv venv
venv\Scripts\activate          # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt

pytest                                   # full suite
pytest -m smoke                          # 7 critical tests
pytest -m regression -n 4                # regression in 4 parallel workers
pytest -m e2e --browser firefox          # order flows in Firefox
pytest tests/test_cart.py --headless     # one file, no browser window
```

### Reports

* HTML: open `reports/report.html`
* Allure: `allure serve reports/allure-results` (needs the [Allure CLI](https://allurereport.org/docs/install/))
* Screenshots of failed tests: `reports/screenshots/`
* Log: `logs/automation.log`

### CI

* **Jenkins** – `Jenkinsfile` runs nightly with `BROWSER`, `SUITE` and `WORKERS` parameters and publishes the Allure report.
* **GitHub Actions** – open the *Actions* tab → *UI tests* → *Run workflow*; reports are uploaded as an artifact.

## Design notes

* **Ads and cookie banner** – the practice site shows Google ads that can cover buttons. `BasePage.handle_popups()` closes the full-page ad, accepts the cookie banner and removes ad frames; `click()` falls back to a JavaScript click if a click is intercepted.
* **Independent tests** – every test creates its own data (Faker + API), so tests can run in any order and in parallel.
* **Explicit waits only** – no `time.sleep()` anywhere in the framework.

> The site under test is a public practice website. Its content or ads can change, so an occasional failure may come from the site itself; the screenshot and log show what happened.

---

**Author:** Gaurav Bharate · [Portfolio](https://gauravbharate.netlify.app) · [GitHub](https://github.com/gaurav0820-alt)
