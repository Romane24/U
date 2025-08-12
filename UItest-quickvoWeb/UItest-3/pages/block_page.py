from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class ReadBlockPage(BasePage):
    # 定位器
    Article1 = (By.XPATH, '//*[@id="root"]/div/div/main/div/div[1]/div/ul/li[1]')

    Article1link = (By.XPATH, '//*[@id="root"]/div/div/main/div/div[1]/div/ul/li[1]/div[1]/div/div[2]/h4/a')

    #存在文章
    def is_article_present(self):
        return self.is_element_present(self.Article1)
    
    #点击进入文章详情
    def click_article(self):
        try:
              self.click(self.Article1link)
              print("点击文章")
              time.sleep(3)
              self.switch_to_new_window()
              time.sleep(3)
              print("进入文章详情页")
        except Exception as e:
            print(e)
    
        