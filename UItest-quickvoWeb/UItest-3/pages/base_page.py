from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
    
    #点击
    def click(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            print('检测到元素%s')
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            print('点击元素%s成功')
            return True
        except:
            print('未检测到元素%s')
            return False
    
    #输入文本
    def enter_text(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)
    
    #获取文本
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text
    
    #存在该元素
    def is_element_present(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            print('检测到元素%s')
            return True
        except:
            print('未检测到元素%s')
            return False
    #切换新窗口
    def switch_to_new_window(self):
        newwindow = self.driver.window_handles[-1]
        self.driver.switch_to.window(newwindow)