import random
import string

import pytest

from pages.login_page import LoginPage

VALID_USERNAME = "Admin"
VALID_PASSWORD = "admin123"


def random_username(prefix: str = "testuser") -> str:
    suffix = "".join(random.choices(string.digits, k=6))
    return f"{prefix}{suffix}"


@pytest.fixture
def logged_in_page(page):
    """Yields a page already authenticated and sitting on the Dashboard."""
    LoginPage(page).goto().login(VALID_USERNAME, VALID_PASSWORD)
    page.wait_for_url("**/dashboard/index")
    return page
