# Test Plan – Antoogle Search Page

## 1. Test Objectives & Context
The main goal of this test plan is to verify that the **Antoogle Search Page** (`https://antoogle.testoneo.com/`) works correctly and safely from an end-user perspective. Testing focuses on automated End-to-End (E2E) regression checks to quickly detect UI or functional defects after code changes.

## 2. Test Basis & Test Items
- **Test Item (Object):** Antoogle web search interface (search input field, `Search!` button, and dynamic results table).
- **Test Basis:** Observed application behavior, DOM structure, and standard web usability/security expectations.

## 3. Test Scope
### In Scope
- Initial UI state on page load (page title, visible and enabled controls, hidden results).
- Empty search submission and default results rendering.
- Valid text search using predefined idioms and custom phrases.
- Handling of Polish diacritics, Unicode characters, emojis, special symbols, and basic XSS strings.
- Query length limit validation (truncation after 50 characters).

### Out of Scope
- Load, stress, and performance testing.
- API / backend testing (the application runs solely on client-side logic).
- Cross-browser testing on Firefox and WebKit (currently scoped to Chromium).

## 4. Test Approach & Test Design Techniques
- **Test Level & Type:** System Testing (End-to-End UI), Functional & Non-functional (basic input sanitization) Testing, Automated Regression Testing.
- **Black-Box Test Design Techniques (ISTQB):**
  - **Equivalence Partitioning (EP):** Grouping inputs into valid partitions (empty input, standard text, Unicode/special characters) and testing representative values.
  - **Boundary Value Analysis (BVA):** Testing input length exceeding the 50-character display limit (500 characters).
- **Automation Architecture:** Python 3.12+ with `pytest` and `pytest-playwright`, structured using the **Page Object Model (POM)** (`pages/search_page.py`) and user-facing role locators (`get_by_role`).

## 5. Test Environment
- **Application URL:** `https://antoogle.testoneo.com/`
- **Local Environment:** Linux (Ubuntu), Python `.venv`, Chromium browser.
- **CI/CD Environment:** GitHub Actions (`ubuntu-latest`) running automatically on every `push` and `pull_request` to `main`.

## 6. Entry and Exit Criteria
- **Entry Criteria:**
  - The test environment (`.venv` and Chromium) is installed and configured.
  - The target URL (`https://antoogle.testoneo.com/`) is accessible.
- **Exit Criteria:**
  - 100% of planned automated test cases (17/17 test executions) pass.
  - No critical or high-severity defects remain open.
  - All test runs pass in the GitHub Actions CI pipeline.

## 7. Product & Project Risks
- **Non-deterministic default list (Product Risk):** The 9 default idioms returned on search are randomized by the app. *Mitigation:* Tests assert the exact row count (10 cells) and the first cell (`#item0`) instead of hardcoded random items.
- **External environment availability (Project Risk):** The test site is hosted externally. *Mitigation:* Playwright auto-waiting and CI failure traces (`trace.zip`) help distinguish network timeouts from real bugs.
