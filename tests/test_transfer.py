import pytest

from pages.login_page import LoginPage
from pages.transfer_page import TransferPage


@pytest.mark.regression
def test_transfer_funds_between_accounts(driver):
    login_page = LoginPage(driver)
    transfer_page = TransferPage(driver)

    login_page.open()
    login_page.login("qatester2027", "qa1543")

    transfer_page.open_transfer_page()

    transfer_page.transfer_funds(
        amount=10,
        from_account="14676",
        to_account="19782"
    )

    success_message = transfer_page.get_success_message()

    assert "Transfer Complete" in success_message