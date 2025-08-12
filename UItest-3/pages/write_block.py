from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import pytest
from utils.mongo_utils import find_one

class WriteBlockPage(BasePage):
    # 使用相对路径和语义化定位
    Title_input = (By.XPATH, '//*[@id="title"]')
    Summary_input = (By.XPATH, '//*[@id="summary"]')
    Cover_input = (By.XPATH, '//*[@id="cover"]')
    Type_select = (By.XPATH, '//*[@id="type"]/label[1]/span[1]/input')
    Content_textarea = (By.XPATH, '//*[@id="root"]/div/div/main/div[1]/div[2]/div/div/div[2]/div[1]')
    Publish_button = (By.XPATH, '//*[@id="root"]/div/div/main/div[2]/div/div/button[1]')

    def fill_form(self, data):
        """填写完整表单"""
        self.enter_text(self.Title_input, data['title'])
        self.enter_text(self.Summary_input, data['summary'])
        #self.enter_text(self.Cover_input, data['cover'])
        #self.click(self.Type_select)
        self.enter_text(self.Content_textarea, data['content'])
        return self
    def click_publish(self):
        return self.click(self.Publish_button)
    
    def test_publish_article(self, publish_data):
        db_article = find_one(
            db_name='test',
            collection_name='articles',
            query={'title': publish_data['title']}
        )
        if db_article:
            print('查询到数据')
        else:
            print('未查询到数据')
        return db_article    
   