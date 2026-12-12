
import os
import pytest


USERNAME = os.getenv("PARABANK_USERNAME")
PASSWORD = os.getenv("PARABANK_PASSWORD")


@pytest.mark.smoke
def test_valid_login(login_page):
    """Verify login with valid credentials."""

    assert USERNAME, "PARABANK_USERNAME is not configured"
    assert PASSWORD, "PARABANK_PASSWORD is not configured"

    login_page.login(USERNAME, PASSWORD)

    assert login_page.is_login_successful(), (
        "Login failed with valid credentials"
    )


@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password",
    [
        ("invalid_user", "invalid_password"),
        ("", "invalid_password"),
        ("invalid_user", ""),
    ],
)
def test_invalid_login(login_page, username, password):
    """Verify login with invalid or empty credentials."""

    login_page.login(username, password)

    assert login_page.is_login_failed(), (
        "Application did not display the expected login failure"
    )
