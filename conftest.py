import pytest
import os
from pathlib import Path
from datetime import datetime
from pages.login_page import LoginPage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def driver():
    options = Options()

    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    else:
        options.add_argument("--start-maximized")

    driver_path = (
        Path(__file__).parent
        / "drivers"
        / "chromedriver-win64"
        / "chromedriver.exe"
    )

    if driver_path.exists() and os.name == "nt":
        service = Service(executable_path=str(driver_path))
        browser = webdriver.Chrome(service=service, options=options)
    else:
        browser = webdriver.Chrome(options=options)

    yield browser

    browser.quit()

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")

        if browser:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = (
                screenshot_dir / f"{item.name}_{timestamp}.png"
            )

            browser.save_screenshot(str(screenshot_path))
            print(f"\nFailure screenshot: {screenshot_path}")