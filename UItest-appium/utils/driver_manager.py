from appium import webdriver
class DriverManager:
  @staticmethod
  def get_driver():
    desired_caps = {
      "platformName":"Android",
      "platformVersion":"7.1.2",
      "deviceName":"nightGod",
      "appActivity":"com.rtc.demo.ui.main.MainActivity",
      "appPackage":"com.meta.rtc_demo_android"
    }
    driver = webdriver.Remote("http://localhost:4723/wd/hub",desired_caps)
    return driver
