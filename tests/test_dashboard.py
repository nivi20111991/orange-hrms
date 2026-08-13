from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage

EXPECTED_WIDGETS = {
    "Time at Work",
    "My Actions",
    "Quick Launch",
    "Employees on Leave Today",
}


def test_dashboard_widgets_are_visible(logged_in_page):
    """Scenario 5: read-only check that the Dashboard renders its widgets after login."""
    dashboard = DashboardPage(logged_in_page)

    expect(dashboard.widget_headers.first).to_be_visible()
    titles = set(dashboard.widget_headers.all_inner_texts())
    assert EXPECTED_WIDGETS.issubset(titles)


def test_quick_launch_navigates_to_assign_leave(logged_in_page):
    """Scenario 6: a Quick Launch card redirects to its target module."""
    dashboard = DashboardPage(logged_in_page)
    dashboard.open_quick_launch("Assign Leave")

    logged_in_page.wait_for_url("**/leave/assignLeave")
    header = logged_in_page.locator("h6", has_text="Assign Leave")
    expect(header).to_be_visible()
