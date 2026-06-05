# PYTHON Automation Project

## Project Overview
This is a Selenium + Pytest automation project for testing the Sauce Demo login flow.

- Uses `pytest` for test execution
- Uses the Page Object Model in pages
- Reads runtime settings from config.ini
- Defines browser setup in conftest.py

---

## Folder Structure

- configuration
  - config.ini — environment URL and default browser settings
- pages
  - base_page.py — generic page actions
  - login_page.py — login page object
- tests
  - test_login.py — login test cases
- utilities
  - configreader.py — reads config values
- conftest.py — `pytest` fixtures and browser options
- pytest.ini — markers and default test options


---

## Prerequisites

- Python 3.14 (or compatible)
- `selenium`
- `pytest`
- `pytest-xdist`

Optional:
- Chrome browser
- Firefox browser
- Edge browser

---

## Setup

1. Activate your virtual environment:
   - `source venv2/bin/activate`

2. Install required packages:
   - `pip install requirements.txt`

3. Verify config file:
   - config.ini

---

## Configuration

config.ini contains:

```ini
[ENV]
BASE_URL=https://www.saucedemo.com/

[EXECUTION]
BROWSER=firefox
HEADLESS=False
```

- `BASE_URL` is the app URL
- `BROWSER` is the default browser used by conftest.py
- `HEADLESS` is present but not yet implemented in the browser fixture

---

## How to Run Tests

Run tests with a browser option:

- `pytest --browser=chrome`
- `pytest --browser=firefox`
- `pytest --browser=edge`

Default browser when not specified is `chrome` because conftest.py sets `default="chrome"`.

### Notes
- pytest.ini includes:
  - `markers` for `smoke` and `regression`
  - `addopts = -n 2` to run tests in parallel with 2 workers

---

## Current Test Flow

1. test_login.py
   - parametrizes login credentials
   - creates `Login_page(driver)`
   - calls `login_obj.login(username, password)`

2. login_page.py
   - extends `Base_class`
   - fills user name, password, and clicks login

3. base_page.py
   - has helper methods:
     - `click_on_element()`
     - `enter_into_element()`

4. conftest.py
   - reads `--browser`
   - opens the browser
   - navigates to `BASE_URL`
   - closes browser after test

5. configreader.py
   - reads values from config.ini
   - currently uses an absolute path (`/Users/shreya/Desktop/PYTHON/...`)

---

## How to Add More Tests

1. Add a new page object in pages
   - use `Base_class` for common actions
   - define locators and page methods

2. Create a new test file in tests
   - import the page object
   - use the `driver` fixture
   - add `pytest.mark.parametrize(...)` if needed

3. If you need new settings:
   - update config.ini
   - read them with `read_config(section, key)` from configreader.py

---

## Suggestions for Improvement

To be extend later:

- Add more page actions in `Base_class`
- Add more tests under tests

