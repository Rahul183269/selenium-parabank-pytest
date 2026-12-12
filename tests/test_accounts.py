import pytest

from pages.login_page import LoginPage
from pages.accounts_page import AccountsPage


@pytest.mark.smoke
def test_account_overview_after_login(driver):
    login_page = LoginPage(driver)
    accounts_page = AccountsPage(driver)

    login_page.open()
    login_page.login("qatester2027", "qa1543")

    assert accounts_page.get_page_title() == "Accounts Overview"
    assert accounts_page.is_account_table_displayed()