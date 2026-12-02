# Playwright + Pytest E2E QA Automation Suite

An end-to-end web automation framework built with **Python**, **Playwright**, and **Pytest** using the **Page Object Model (POM)** design pattern. The suite automates positive and negative user journeys against the public [SauceDemo](https://www.saucedemo.com/) e-commerce application, automatically generating self-contained HTML test reports and capturing full-page screenshots on failure.

## Test Execution Results

<img src="terminal_results.png" alt="Pytest Playwright Terminal Results" width="800">

<img src="html_report.png" alt="Pytest HTML Test Report" width="800">

## Framework Architecture (Page Object Model)

```text
playwright-ecommerce-qa-suite/
├── pages/
│   ├── login_page.py           # Login locators & authentication actions
│   ├── inventory_page.py       # Product sorting, price parsing & cart badge checks
│   └── cart_checkout_page.py   # Cart review, checkout form & order confirmation
├── tests/
│   ├── test_login.py           # Positive & negative authentication test cases
│   └── test_ecommerce_flow.py  # Sorting, multi-item cart & full E2E checkout
├── conftest.py                 # Pytest hook for automatic screenshots on failure
├── pytest.ini                  # Default test discovery & self-contained HTML report config
└── requirements.txt            # Python dependencies
```

## Automated Test Coverage (6/6 Passing)

| Module | Test Case | Type | Verification |
| :--- | :--- | :--- | :--- |
| `test_login.py` | `test_valid_login` | Positive | Verifies standard user redirect & inventory visibility |
| `test_login.py` | `test_locked_out_user_shows_error` | Negative | Confirms locked-out account displays expected error banner |
| `test_login.py` | `test_invalid_password_shows_error` | Negative | Confirms mismatched credentials are rejected cleanly |
| `test_ecommerce_flow.py` | `test_sort_products_price_low_to_high` | Functional | Parses all item prices and asserts ascending sort order |
| `test_ecommerce_flow.py` | `test_add_multiple_items_to_cart` | Functional | Adds 2 items and verifies dynamic cart badge count (`2`) |
| `test_ecommerce_flow.py` | `test_end_to_end_checkout_flow` | E2E | Completes login → add to cart → checkout → order confirmation |

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
pytest --headed
```

After execution, open `reports/test_report.html` in any browser to view the self-contained HTML report.

## Author

**Amith Shaik** — IT Support Professional, QA Automation & Aspiring Network Engineer (B.Tech CSE; PG Diplomas in Information Security Management & Software and Systems Testing).
