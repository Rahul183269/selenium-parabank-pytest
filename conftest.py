import pytest
from pathlib import Path
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def driver():
    driver_path = (
        Path(__file__).parent
        / "drivers"
        / "chromedriver-win64"
        / "chromedriver.exe"
    )

    service = Service(executable_path=str(driver_path))

    options = Options()
    options.add_argument("--start-maximized")

    browser = webdriver.Chrome(service=service, options=options)

    yield browser

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = (
                screenshot_dir / f"{item.name}_{timestamp}.png"
            )

            driver.save_screenshot(str(screenshot_path))
            print(f"\nFailure screenshot: {screenshot_path}")