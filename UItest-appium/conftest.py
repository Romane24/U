import pytest
from utils.driver_manager import DriverManager
@pytest.fixture(scope='function')
def driver():
    driver = DriverManager.get_driver()
    yield driver
    driver.quit()

@pytest.fixture
def list_page(driver):
    from pages.list_page import ListPage
    return ListPage(driver)