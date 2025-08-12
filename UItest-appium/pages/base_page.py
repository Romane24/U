from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy
from utils.logger import get_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = get_logger(self.__class__.__name__)

    def wait_visibility(self, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator))
            return element
        except Exception as e:
            self.logger.error(f"元素不可见: {locator}, 错误: {e}")
            self.driver.save_screenshot(f"reports/{self.__class__.__name__}_error.png")
            raise

    def safe_click(self, locator, timeout=10):
        try:
            element = self.wait_visibility(locator, timeout)
            element.click()
            self.logger.info(f"点击元素: {locator}")
        except Exception as e:
            self.logger.error(f"点击失败: {locator}, 错误: {e}")
            self.driver.save_screenshot(f"reports/{self.__class__.__name__}_click_error.png")
            raise

    def input_text(self, locator, text, timeout=10):
        try:
            element = self.wait_visibility(locator, timeout)
            element.clear()
            element.send_keys(text)
            self.logger.info(f"输入文本: {text} 到 {locator}")
        except Exception as e:
            self.logger.error(f"输入失败: {locator}, 错误: {e}")
            self.driver.save_screenshot(f"reports/{self.__class__.__name__}_input_error.png")
            raise