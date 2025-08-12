import pytest
from selenium import webdriver
from utils.driver_manager import DriverManager 

@pytest.fixture(scope='function' )
def browser():
  # 初始化浏览器
  driver = DriverManager.get_driver()#使用我们自定义的驱动管理
  yield driver
  # 关闭浏览器
  driver.quit()

@pytest.fixture
def login_page(browser):
  from pages.login_page import LoginPage
  page = LoginPage(browser)
  page.open()
  return LoginPage(browser)

@pytest.fixture
def home_page(browser):
  from pages.home_page import HomePage
  return HomePage(browser)

@pytest.fixture
def read_page(browser):
  from pages.read_block import ReadBlockPage
  return ReadBlockPage(browser)

@pytest.fixture
def write_page(browser):
  from pages.write_block import WriteBlockPage
  return WriteBlockPage(browser)


