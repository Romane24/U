from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class LoginPage(BasePage):
    # 定位器
    USERNAME_INPUT = (By.ID, "login_username")
    PASSWORD_INPUT = (By.ID, "login_password")
    LOGIN_BUTTON = (By.XPATH, '//*[@id="login"]/div[3]/div/div/div/div/button')
    ERROR_MESSAGE = (By.XPATH, "/html/body/div[2]/div/div/div/div/span[2]")
    SUCCESS_MESSAGE = (By.XPATH, "/html/body/div[2]/div/div/div/div/span[2]")
    def open(self):
        self.driver.get('http://songmingyang.asia')
        return self
    def login(self, username, password):
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        time.sleep(3)
    
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)  