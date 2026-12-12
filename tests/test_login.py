import pytest

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_with_valid_credentials(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("qatester2027", "qa1543")

    assert "Accounts Overview" in driver.page_source


@pytest.mark.parametrize(
    "username,password,expected_message",
    [
        (
            "invalid_user",
            "wrong_password",
            "could not be verified",
        ),
        (
            "",
            "wrong_password",
            "please enter a username and password",
        ),
        (
            "qa_tester_wrong",
            "",
            "please enter a username and password",
        ),
    ],
)
@pytest.mark.regression
def test_login_with_invalid_credentials(
    driver, username, password, expected_message
):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    error_message = login_page.get_text(
        ("xpath", "//p[@class='error']")
    )

    assert expected_message in error_message.lower()