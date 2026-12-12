from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

from pages.base_page import BasePage
from config import DEFAULT_TIMEOUT


class TransferPage(BasePage):

    TRANSFER_LINK = (By.LINK_TEXT, "Transfer Funds")
    AMOUNT = (By.ID, "amount")
    FROM_ACCOUNT = (By.ID, "fromAccountId")
    TO_ACCOUNT = (By.ID, "toAccountId")
    TRANSFER_BUTTON = (
        By.CSS_SELECTOR,
        "input.button[value='Transfer']"
    )
    SUCCESS_MESSAGE = (By.ID, "showResult")

    def open_transfer_page(self):
        self.click(self.TRANSFER_LINK)

    def wait_for_accounts(self):
        def accounts_loaded(driver):
            try:
                from_options = Select(
                    driver.find_element(*self.FROM_ACCOUNT)
                ).options

                to_options = Select(
                    driver.find_element(*self.TO_ACCOUNT)
                ).options

                return len(from_options) > 1 and len(to_options) > 1

            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(
            accounts_loaded
        )

    def select_account(self, locator, account_number):
        def select_option(driver):
            try:
                dropdown = Select(driver.find_element(*locator))
                dropdown.select_by_visible_text(str(account_number))
                return True
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(
            select_option
        )

    def transfer_funds(self, amount, from_account, to_account):
        self.wait_for_accounts()

        self.type(self.AMOUNT, str(amount))

        self.select_account(self.FROM_ACCOUNT, from_account)
        self.select_account(self.TO_ACCOUNT, to_account)

        self.click(self.TRANSFER_BUTTON)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)