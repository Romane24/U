from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class HomePage(BasePage):
    # 定位器
    预连接按钮 = (By.XPATH, '//*[@id="app"]/div/div/div/div[2]/div/div/div[1]/div/div[1]/div')

    用户名输入框 = (By.XPATH, '/html/body/div[1]/div/div/div/div[2]/div/div/div[1]/div/div[7]/div/div[1]/div[2]/input')

    昵称输入框 = (By.XPATH, '/html/body/div[1]/div/div/div/div[2]/div/div/div[1]/div/div[8]/div/div[1]/div/input')

    随机昵称 = (By.XPATH, '//*[@id="app"]/div/div/div/div[2]/div/div/div[1]/div/div[8]/div/div[2]/div')

    随机用户名 = (By.XPATH, '//*[@id="app"]/div/div/div/div[2]/div/div/div[1]/div/div[7]/div/div[2]/div')

    下一步按钮 = (By.XPATH, '//*[@id="app"]/div/div/div/div[2]/div/div/div[1]/div/div[9]/button')

    模式选择下拉框 = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div/div/div[1]/div/div[2]/div/div')

    房间号输入框 = (By.XPATH, '/html/body/div[1]/div/div/div[1]/div[2]/div/div/div[1]/div/div[9]/div/div[1]/div/input')

    麦克风开关 = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div/div/div[1]/div/div[11]/div[2]/div[1]/div[1]/div[2]/div/span')

    摄像头开关 = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div/div/div[1]/div/div[11]/div[2]/div[1]/div[2]/div[2]/div/span')

    上一步 = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div/div/div[1]/div/div[12]/button[1]')

    加入会议按钮 = (By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div/div/div[1]/div/div[12]/button[2]')

    def 打开浏览器(self):
        self.driver.get('https://test-demo.quickvo.org/')

    def 输入用户名(self, username):
        self.enter_text(self.用户名输入框, username)
    def 输入昵称(self, nickname):
        self.enter_text(self.昵称输入框, nickname)
    def 下一步(self):
        self.click(self.下一步按钮)
    def 输入房间号(self, room_id):
        self.enter_text(self.房间号输入框, room_id)
    def 加入会议(self):
        self.click(self.加入会议按钮)
    def 打开摄像头(self):
        self.click(self.摄像头开关)
    def 打开麦克风(self):
        self.click(self.麦克风开关)
    
        