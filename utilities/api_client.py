"""Thin client for the public AutomationExercise REST API.

Used to create and delete test accounts quickly, so UI tests only exercise
the feature under test instead of repeating the sign-up flow every time.
"""
import requests

from utilities.config_reader import ConfigReader
from utilities.logger import get_logger


class AutomationExerciseAPI:
    def __init__(self):
        self.base_url = ConfigReader.api_base_url()
        self.session = requests.Session()
        self.log = get_logger("API")

    def _send(self, method: str, endpoint: str, data: dict | None = None) -> dict:
        url = f"{self.base_url}/{endpoint}"
        response = self.session.request(method, url, data=data, timeout=30)
        self.log.info("%s %s -> HTTP %s", method, url, response.status_code)
        response.raise_for_status()
        return response.json()  # the API returns its own responseCode inside the JSON body

    def create_account(self, user: dict) -> dict:
        payload = {
            "name": user["name"], "email": user["email"], "password": user["password"],
            "title": user["title"], "birth_date": user["day"], "birth_month": user["month"],
            "birth_year": user["year"], "firstname": user["first_name"], "lastname": user["last_name"],
            "company": user["company"], "address1": user["address1"], "address2": user["address2"],
            "country": user["country"], "zipcode": user["zipcode"], "state": user["state"],
            "city": user["city"], "mobile_number": user["mobile"],
        }
        return self._send("POST", "createAccount", payload)

    def verify_login(self, email: str, password: str) -> dict:
        return self._send("POST", "verifyLogin", {"email": email, "password": password})

    def delete_account(self, email: str, password: str) -> dict:
        return self._send("DELETE", "deleteAccount", {"email": email, "password": password})

    def get_products(self) -> dict:
        return self._send("GET", "productsList")
