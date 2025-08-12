from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchPage:
    """严格按照您报错需求实现的搜索页面类"""
    
    def __init__(self, driver):
        """
        初始化方法
        :param driver: 必须传入已初始化的WebDriver对象
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # 百度搜索页元素定位器（可根据实际修改）
        self.search_box = (By.ID, 'kw')  # 搜索框
        self.search_btn = (By.ID, 'su')  # 搜索按钮

    def get_url(self, url):
        """
        严格按照报错需求实现的方法
        :param url: 要打开的网址（如ini.url传递的值）
        :return: 返回self以支持链式调用
        """
        self.driver.get(url)
        return self  # 重要：保持链式调用兼容性

    def input_search(self, keyword):
        """输入搜索关键词"""
        self.wait.until(
            EC.visibility_of_element_located(self.search_box)
        ).send_keys(keyword)
        return self

    def click_search(self):
        """点击搜索按钮"""
        self.wait.until(
            EC.element_to_be_clickable(self.search_btn)
        ).click()
        return self

    def search(self, keyword):
        """组合操作：输入关键词并搜索"""
        return self.input_keyword(keyword).click_search()
    def get_source(self):
        """获取页面源代码（对应您的test_001需要）"""
        return self.driver.page_source
    def imagine(self):
        """获取搜索候选建议列表（对应您的test_002需要）"""
        try:
            elements = self.wait.until(
                EC.presence_of_all_elements_located(self.suggest_list)
            )
            return [e.text for e in elements]
        except:
            return []