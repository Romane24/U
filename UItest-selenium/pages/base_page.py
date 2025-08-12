from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.logger = get_logger(self.__class__.__name__)
    
    #点击
    def click(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            get_logger.info(f'点击元素{locator}成功')
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            get_logger.info(f'点击元素{locator}成功')
            return True
        except Exception as a :
            get_logger.error(f'点击元素{locator}失败,错误{a}')
            self.driver.save_screenshot(f'reports/点击元素{locator}error.png')
            return False
    
    #输入文本
    def enter_text(self, locator, text):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            self.logger.info(f'输入元素{text}到元素{locator}成功')
        except Exception as a :
            get_logger.error(f'输入元素{locator}失败,错误{a}')
            self.driver.save_screenshot(f'reports/输入元素{locator}文本error.png')
            return False
    #获取文本
    def get_text(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.logger.info(f'获取元素{locator}的文本成功')
            return element.text
        except Exception as a :
            get_logger.error(f'获取元素{locator}的文本失败,错误{a}')
            self.driver.save_screenshot(f'reports/获取元素{locator}文本error.png')
            return False    
    #存在该元素
    def is_element_present(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            self.logger.info(f'元素{locator}已存在')
            return True
        except Exception as a :
            self.logger.error(f'元素{locator}不存在错误:{a}')
            self.driver.save_screenshot(f'reports/未检测到元素{locator}error.png')
            return False
    #切换新窗口
    def switch_to_new_window(self):
        newwindow = self.driver.window_handles[-1]
        self.driver.switch_to.window(newwindow)