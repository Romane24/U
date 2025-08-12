import pytest
from selenium import webdriver
from utils.driver_manager import DriverManager 
from selenium.webdriver.edge.options import Options

edge_options = Options()


@pytest.fixture(scope='function' )
def browser():
  # 初始化浏览器
  driver = DriverManager.get_driver()#使用我们自定义的驱动管理
  yield driver
  # 关闭浏览器
  driver.quit()

@pytest.fixture
def home_page(browser):
  from pages.home_page import HomePage
  page = HomePage(browser)
  page.打开浏览器()
  return HomePage(browser)


