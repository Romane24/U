import unittest
from selenium import webdriver
from page.webpage import WebPage

class TestWebPage(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.web_page = WebPage(cls.driver)

    def test_get_url(self):
        self.web_page.get_url("https://www.example.com")
        self.assertIn("Example Domain", self.web_page.get_source)

    def test_input_text(self):
        self.web_page.get_url("https://www.example.com")
        locator = ("xpath", "//input[@id='input-id']")  # Replace with actual locator
        self.web_page.input_text(locator, "Test Input")
        self.assertEqual(self.web_page.element_text(locator), "Test Input")

    def test_click(self):
        self.web_page.get_url("https://www.example.com")
        locator = ("xpath", "//button[@id='button-id']")  # Replace with actual locator
        self.web_page.is_click(locator)
        # Add assertions to verify the click action

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main()