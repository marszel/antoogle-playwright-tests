# Antoogle Playwright E2E Test Automation

[![Playwright Tests](https://github.com/marszel/antoogle-playwright-tests/actions/workflows/playwright.yml/badge.svg)](https://github.com/marszel/antoogle-playwright-tests/actions/workflows/playwright.yml)

End-to-end test automation framework for the [Antoogle Search Page](https://antoogle.testoneo.com/) built with **Python**, **Playwright**, and **Pytest** following the **Page Object Model (POM)** design pattern.

## Tech Stack
- **Python 3.12+**
- **Playwright** (`pytest-playwright`) – browser automation with auto-waiting and web-first assertions
- **Pytest** – test runner, fixtures (`conftest.py`), and parametrization (`@pytest.mark.parametrize`)
- **GitHub Actions** – CI/CD pipeline running tests on every push and pull request to `main`

## Project Structure
```text
antoogle-playwright-tests/
├── .github/
│   └── workflows/
│       └── playwright.yml      # CI pipeline configuration
├── docs/
│   ├── TEST_CASES.md           # ISTQB test case specification
│   └── TEST_PLAN.md            # ISTQB test plan
├── pages/
│   ├── __init__.py
│   └── search_page.py          # Page Object for Antoogle Search Page
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Shared Pytest fixtures
│   └── test_search.py          # E2E & boundary test scenarios
├── .gitignore
├── pytest.ini                  # Pytest base URL & pythonpath settings
├── requirements.txt            # Pinned Python dependencies
└── README.md
```

## Covered Test Scenarios
- **Initial UI State:** Verifies page title, search input visibility/emptiness, enabled search button, and hidden results section before submission.
- **Empty Search Submission:** Verifies that submitting an empty query displays the `Results:` header and 10 table cells (an empty first cell followed by 9 default items).
- **Parametrized Search Queries:** Validates exact matching of 10 distinct search queries in the top result cell.
- **Internationalization & Special Characters:** Tests Polish diacritics, Unicode characters, emojis, special symbols, and XSS payload strings rendered safely as plain text.
- **Boundary Value Analysis (Query Length):** Verifies that long queries (500 characters) are truncated by the application after 50 characters with an ellipsis (`...`).

## Local Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/marszel/antoogle-playwright-tests.git
   cd antoogle-playwright-tests
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies and Playwright browser:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

4. **Run tests:**
   ```bash
   # Headless mode (default)
   pytest

   # Headed mode (with visible browser window)
   pytest --headed
   ```
   
## Test Documentation
- [Test Plan (ISTQB)](docs/TEST_PLAN.md)
- [Test Cases (ISTQB)](docs/TEST_CASES.md)