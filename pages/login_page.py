
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import BASE_URL


class LoginPage(BasePage):

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[value='Log In']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "#rightPanel p")

    def open(self):
        self.open_url(BASE_URL)

    def login(self, username, password):
        self.open()
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def is_login_successful(self):
        return self.is_visible(
            (By.LINK_TEXT, "Log Out")
        )

    def is_login_failed(self):
        return self.is_visible(self.ERROR_MESSAGE)
