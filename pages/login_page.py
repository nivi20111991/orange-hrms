from playwright.sync_api import Page

from pages.base_page import BasePage

LOGIN_PATH = "/web/index.php/auth/login"


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_alert = page.locator(".oxd-alert-content-text")
        self.field_messages = page.locator(".oxd-input-group__message")

    def goto(self) -> "LoginPage":
        self.page.goto(LOGIN_PATH)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def submit_empty_form(self) -> "LoginPage":
        self.login_button.click()
        return self
