import re

from playwright.sync_api import expect

from conftest import VALID_PASSWORD, VALID_USERNAME
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


def test_valid_login_redirects_to_dashboard(page):
    """Scenario 1: valid credentials log the user in and land on the Dashboard."""
    login = LoginPage(page).goto()
    login.login(VALID_USERNAME, VALID_PASSWORD)

    page.wait_for_url("**/dashboard/index")
    dashboard = DashboardPage(page)
    expect(dashboard.header).to_be_visible()


def test_invalid_login_shows_error_message(page):
    """Scenario 2: wrong credentials keep the user on the login page with an error."""
    login = LoginPage(page).goto()
    login.login("Admin", "wrong-password")

    expect(login.error_alert).to_have_text("Invalid credentials")
    expect(page).to_have_url(re.compile(r"auth/login"))


def test_empty_credentials_show_required_validation(page):
    """Scenario 3: submitting the login form empty triggers per-field validation."""
    login = LoginPage(page).goto()
    login.submit_empty_form()

    expect(login.field_messages.first).to_have_text("Required")
    assert login.field_messages.count() == 2


def test_logout_redirects_to_login_page(logged_in_page):
    """Scenario 4: logging out from the Dashboard returns the user to the login page."""
    dashboard = DashboardPage(logged_in_page)
    dashboard.logout()

    logged_in_page.wait_for_url("**/auth/login")
    login = LoginPage(logged_in_page)
    expect(login.login_button).to_be_visible()
