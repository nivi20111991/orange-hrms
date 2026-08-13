from playwright.sync_api import expect

from conftest import random_username
from pages.admin_users_page import AdminUsersPage


def test_admin_add_new_user_successfully(logged_in_page):
    """Scenario 7: submitting the Add User form creates a user and returns to the list."""
    username = random_username()
    admin = AdminUsersPage(logged_in_page).goto()
    form = admin.click_add()
    form.fill_new_user(username)
    form.save()

    logged_in_page.wait_for_url("**/viewSystemUsers")
    admin.search_by_username(username)
    expect(admin.rows).to_have_count(1)
    expect(admin.rows.first).to_contain_text(username)


def test_admin_search_existing_user(logged_in_page):
    """Scenario 8: searching by username filters the system users table (read-only)."""
    admin = AdminUsersPage(logged_in_page).goto()
    admin.search_by_username("Admin")

    expect(admin.rows.first).to_be_visible()
    assert admin.row_count() >= 1
    expect(admin.rows.first).to_contain_text("Admin")


def test_admin_edit_user_status(logged_in_page):
    """Scenario 9: editing a user's status persists and is reflected back in the list."""
    username = random_username()
    admin = AdminUsersPage(logged_in_page).goto()
    form = admin.click_add()
    form.fill_new_user(username, status="Enabled")
    form.save()
    logged_in_page.wait_for_url("**/viewSystemUsers")

    admin.search_by_username(username)
    edit_form = admin.edit_first_row()
    edit_form.select_status("Disabled")
    edit_form.save()

    logged_in_page.wait_for_url("**/viewSystemUsers")
    admin.search_by_username(username)
    expect(admin.rows.first).to_contain_text("Disabled")


def test_admin_add_user_duplicate_username_shows_error(logged_in_page):
    """Scenario 10: reusing an existing username is rejected with a validation error."""
    username = random_username()
    admin = AdminUsersPage(logged_in_page).goto()
    form = admin.click_add()
    form.fill_new_user(username)
    form.save()
    logged_in_page.wait_for_url("**/viewSystemUsers")

    admin.goto()
    dup_form = admin.click_add()
    dup_form.fill_new_user(username)
    dup_form.save()

    expect(dup_form.field_messages.first).to_have_text("Already exists")
