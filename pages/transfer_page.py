from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from config import DEFAULT_TIMEOUT


class TransferPage(BasePage):

    TRANSFER_LINK = (By.LINK_TEXT, "Transfer Funds")
    AMOUNT = (By.ID, "amount")
    FROM_ACCOUNT = (By.ID, "fromAccountId")
    TO_ACCOUNT = (By.ID, "toAccountId")
    TRANSFER_BUTTON = (By.CSS_SELECTOR, "input.button[value='Transfer']")
    SUCCESS_MESSAGE = (By.ID, "showResult")

    def open_transfer_page(self):
        self.click(self.TRANSFER_LINK)

    def wait_for_accounts(self):
        WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(
            lambda driver: len(
                Select(driver.find_element(*self.FROM_ACCOUNT)).options
            ) > 1
        )

        WebDriverWait(self.driver, DEFAULT_TIMEOUT).until(
            lambda driver: len(
                Select(driver.find_element(*self.TO_ACCOUNT)).options
            ) > 1
        )

    def transfer_funds(self, amount, from_account, to_account):
        self.wait_for_accounts()

        self.type(self.AMOUNT, str(amount))

        Select(self.find(self.FROM_ACCOUNT)).select_by_visible_text(
            str(from_account)
        )

        Select(self.find(self.TO_ACCOUNT)).select_by_visible_text(
            str(to_account)
        )

        self.click(self.TRANSFER_BUTTON)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)