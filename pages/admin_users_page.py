from playwright.sync_api import Page

from pages.base_page import BasePage

ADMIN_USERS_PATH = "/web/index.php/admin/viewSystemUsers"


class AdminUsersPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.add_button = page.get_by_role("button", name="Add")
        self.search_button = page.get_by_role("button", name="Search")
        self.rows = page.locator(".oxd-table-body .oxd-table-row")

    def goto(self) -> "AdminUsersPage":
        self.page.goto(ADMIN_USERS_PATH)
        return self

    def search_by_username(self, username: str) -> "AdminUsersPage":
        self.input_by_label("Username").fill(username)
        self.search_button.click()
        self.page.wait_for_load_state("networkidle")
        return self

    def row_count(self) -> int:
        return self.rows.count()

    def click_add(self) -> "UserForm":
        self.add_button.click()
        return UserForm(self.page)

    def edit_first_row(self) -> "UserForm":
        self.rows.first.locator(".oxd-icon.bi-pencil-fill").click()
        return UserForm(self.page)


class UserForm(BasePage):
    """Shared page object for the Add User / Edit User forms."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.role_dropdown = page.locator(".oxd-select-text").first
        self.status_dropdown = page.locator(".oxd-select-text").nth(1)
        self.employee_name_input = page.get_by_placeholder("Type for hints...")
        self.save_button = page.get_by_role("button", name="Save")
        self.field_messages = page.locator(".oxd-input-group__message")

    def select_role(self, role: str) -> "UserForm":
        self.role_dropdown.click()
        self.page.locator(".oxd-select-dropdown span", has_text=role).first.click()
        return self

    def select_status(self, status: str) -> "UserForm":
        self.status_dropdown.click()
        self.page.locator(".oxd-select-dropdown span", has_text=status).first.click()
        return self

    def select_employee(self, query: str = "a") -> "UserForm":
        self.employee_name_input.fill(query)
        self.page.wait_for_selector(
            ".oxd-autocomplete-option:not(:has-text('Searching'))", timeout=10_000
        )
        self.page.locator(".oxd-autocomplete-option").first.click()
        return self

    def set_username(self, username: str) -> "UserForm":
        self.input_by_label("Username").fill(username)
        return self

    def set_password(self, password: str) -> "UserForm":
        self.input_by_label("Password").fill(password)
        self.input_by_label("Confirm Password").fill(password)
        return self

    def save(self) -> None:
        self.save_button.click()

    def fill_new_user(
        self,
        username: str,
        password: str = "Test@1234",
        role: str = "ESS",
        status: str = "Enabled",
    ) -> "UserForm":
        self.select_role(role)
        self.select_employee()
        self.select_status(status)
        self.set_username(username)
        self.set_password(password)
        return self
