# OrangeHRM Demo — Test Automation

Pytest + Playwright suite covering 10 scenarios against the public
[OrangeHRM demo](https://opensource-demo.orangehrmlive.com/) across Login,
Dashboard, and Admin modules. Uses the Page Object Model.

## Setup

```powershell
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
```

## Run

```powershell
.venv\Scripts\python -m pytest
```

Runs headed against Chromium by default (see `pytest.ini`) and writes an
HTML report to `report.html`. Use `--headed=false`/override addopts for
headless runs, e.g.:

```powershell
.venv\Scripts\python -m pytest -p no:cacheprovider --headed=false
```

Run a single file or test:

```powershell
.venv\Scripts\python -m pytest tests/test_login.py
.venv\Scripts\python -m pytest tests/test_admin.py::test_admin_add_new_user_successfully
```

## Structure

```
pages/               Page Object Model classes
  base_page.py        Shared helpers (label-scoped input lookup)
  login_page.py
  dashboard_page.py
  admin_users_page.py  System user list, search, add/edit form
tests/
  test_login.py        Scenarios 1-4 (valid/invalid/empty login, logout)
  test_dashboard.py    Scenarios 5-6 (widgets read, quick launch redirect)
  test_admin.py        Scenarios 7-10 (add, search, edit, duplicate)
conftest.py           `logged_in_page` fixture + test data helpers
pytest.ini            base_url, headed chromium, HTML report
```

## Notes

- This runs against a shared public demo instance — data (employees, users)
  can change or reset over time. Tests that need an employee record search
  broadly (`"a"`) rather than hardcoding a name, and tests that create users
  generate a random username per run to avoid collisions.
- Credentials (`Admin` / `admin123`) are the site's published demo
  credentials, not secrets.
