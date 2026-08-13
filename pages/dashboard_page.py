from playwright.sync_api import Page

from pages.base_page import BasePage

DASHBOARD_PATH = "/web/index.php/dashboard/index"


class DashboardPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.header = page.locator("h6", has_text="Dashboard")
        self.widget_headers = page.locator(".orangehrm-dashboard-widget-header")
        self.user_dropdown = page.locator(".oxd-userdropdown-tab")

    def quick_launch_card(self, name: str):
        return self.page.locator(".orangehrm-quick-launch-card").filter(has_text=name)

    def open_quick_launch(self, name: str) -> "DashboardPage":
        self.quick_launch_card(name).click()
        return self

    def logout(self) -> None:
        self.user_dropdown.click()
        self.page.get_by_text("Logout", exact=True).click()
