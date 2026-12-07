"""Generates unique, realistic test users so tests never depend on each other."""
import uuid

from faker import Faker

fake = Faker("en_IN")


def new_user() -> dict:
    first, last = fake.first_name(), fake.last_name()
    return {
        "name": f"{first} {last}",
        "email": f"{first.lower()}.{uuid.uuid4().hex[:8]}@qa-testmail.com",
        "password": "Test@" + uuid.uuid4().hex[:6],
        "title": "Mr",
        "day": "10",
        "month": "5",
        "year": "1998",
        "first_name": first,
        "last_name": last,
        "company": "QA Labs",
        "address1": fake.street_address(),
        "address2": "Near City Mall",
        "country": "India",
        "state": "Maharashtra",
        "city": "Pune",
        "zipcode": "411039",
        "mobile": "9" + str(uuid.uuid4().int)[:9],
    }


def payment_details(user: dict) -> dict:
    """Dummy card data accepted by the practice site (no real payment is made)."""
    return {
        "name_on_card": user["name"],
        "card_number": "4242424242424242",
        "cvc": "123",
        "expiry_month": "12",
        "expiry_year": "2030",
    }
