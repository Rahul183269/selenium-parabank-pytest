from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AccountsPage(BasePage):

    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Accounts Overview')]")
    ACCOUNT_TABLE = (By.ID, "accountTable")

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def is_account_table_displayed(self):
        return self.find(self.ACCOUNT_TABLE).is_displayed()