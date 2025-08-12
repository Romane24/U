from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class HomePage(BasePage):
    # 定位器
    #查看全部博客
    READBLOCK_BTN = (By.XPATH, '//*[@id="root"]/div/aside/div/ul/li[2]')
    #写博客
    WRITEBLOCK_BTN = (By.XPATH, '//*[@id="root"]/div/aside/div/ul/li[3]')
    #管理页面
    MANAGE_BTN = (By.XPATH, '//*[@id="root"]/div/aside/div/ul/li[4]')
    #用户
    USER_BTN = (By.XPATH, '//*[@id="root"]/div/aside/div/ul/li[5]')
    #权限
    PROFESSION_BTN = (By.XPATH, '//*[@id="root"]/div/aside/div/ul/li[6]')
    #审核文章
    AUDIT_BTN = (By.XPATH,'//*[@id="root"]/div/aside/div/ul/li[7]')
    #头像
    AVATAR = (By.XPATH, '//*[@id="root"]/div/div/header/a/span/img')
    #退出登录
    LOGOUT_BTN = (By.XPATH, '//*[@id="root"]/div/div/header/div/div[2]/a[2]')
    
    #进入查看全部博客页面
    def enter_readblock(self):
        self.click(self.READBLOCK_BTN)
     #进入进入写博客页面
    def enter_writeblock(self):
        self.click(self.WRITEBLOCK_BTN)

     #进入网站管理页面
    def enter_manage(self):
        self.click(self.MANAGE_BTN)
     #进入用户管理页面
    def enter_user(self):
        self.click(self.USER_BTN)
     #进入权限页面
    def enter_profession(self):
        self.click(self.PROFESSION_BTN)
     #进入审核文章页面
    def enter_audit(self):
        self.click(self.AUDIT_BTN)
    