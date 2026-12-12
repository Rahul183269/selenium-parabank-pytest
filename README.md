# Selenium ParaBank E2E Automation Framework

![Selenium E2E Tests](https://github.com/Rahul183269/selenium-parabank-pytest/actions/workflows/selenium-tests.yml/badge.svg)

## Project Overview

An End-to-End (E2E) UI automation testing framework developed using Python, Selenium WebDriver, and Pytest to automate essential banking workflows in the ParaBank demo application.

The framework follows the Page Object Model (POM) design pattern and integrates with GitHub Actions for continuous integration and automated test execution.

## Tech Stack

- Python 3.12+
- Selenium WebDriver
- Pytest
- Pytest HTML
- Page Object Model (POM)
- Git and GitHub
- GitHub Actions
- Chrome Browser

## Automated Test Scenarios

| Module | Test Scenarios |
|---|---|
| Browser | Browser launch validation |
| Login | Valid login |
| Login | Invalid credentials |
| Login | Empty username |
| Login | Empty password |
| Accounts | Account overview after login |
| Transfer | Fund transfer between accounts |

**Total: 7 automated test cases**

## Project Structure

```text
selenium-parabank-pytest/
│
├── .github/
│   └── workflows/
│       └── selenium-tests.yml
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── accounts_page.py
│   └── transfer_page.py
│
├── tests/
│   ├── test_browser.py
│   ├── test_login.py
│   ├── test_accounts.py
│   └── test_transfer.py
│
├── test_data/
├── drivers/
├── reports/
├── screenshots/
│
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Rahul183269/selenium-parabank-pytest.git
cd selenium-parabank-pytest
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Configure Credentials

Set your ParaBank demo account credentials using environment variables.

Windows PowerShell:

```powershell
$env:PARABANK_USERNAME="your_demo_username"
$env:PARABANK_PASSWORD="your_demo_password"
```

For GitHub Actions, configure the following repository secrets:

- `PARABANK_USERNAME`
- `PARABANK_PASSWORD`

Never commit actual credentials to the repository.

## Execute Tests

Run all tests:

```bash
python -m pytest -v
```

Run smoke tests:

```bash
python -m pytest -m smoke -v
```

Run regression tests:

```bash
python -m pytest -m regression -v
```

Generate an HTML report:

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

## CI/CD Integration

The project uses GitHub Actions to automatically execute tests on pushes and pull requests targeting the `main` branch.

The workflow includes:

- Repository checkout.
- Python environment setup.
- Dependency installation.
- Automated Selenium test execution.
- HTML report generation.
- Report upload as a GitHub Actions artifact.

## Latest CI Execution

**Verified result: 7 passed**

- All seven automated test cases passed in GitHub Actions.
- HTML report generated successfully.
- Report uploaded as a workflow artifact.

## Application Under Test

[ParaBank Demo Banking Application](https://parabank.parasoft.com/parabank/index.htm)

## Future Enhancements

- Expand test coverage with additional banking workflows.
- Add API testing integration.
- Improve test data management.
- Add cross-browser execution.
- Enhance logging and failure reporting.

## Test Execution Evidence

### GitHub Actions CI/CD

![GitHub Actions Success](docs/images/github-actions.png)

### Automated Test Results

![Pytest Results](docs/images/test-results.png)

### Project Structure

![Project Structure](docs/images/project-structure.png)


## Author

QA Automation Testing Portfolio Project

Developed using Python, Selenium WebDriver, and Pytest.
