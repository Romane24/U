from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.options import Options

class DriverManager:
    # 类变量定义驱动路径（两种方式任选其一）
    EDGE_PATH = r"D:\U\UItest-3\msedgedriver.exe"  # 方式1：手动指定路径
    USE_AUTO_MANAGER = False  # 方式2：设置为True则自动管理驱动

    @staticmethod
    def get_driver(browser='edge'):
        if browser == 'edge':
            options = Options()
            # 自动允许摄像头和麦克风权限
            options.add_argument("--use-fake-ui-for-media-stream")
            options.add_argument("--use-fake-device-for-media-stream")
            if DriverManager.USE_AUTO_MANAGER:
                service = EdgeService(EdgeChromiumDriverManager().install())
            else:
                service = EdgeService(executable_path=DriverManager.EDGE_PATH)
            driver = webdriver.Edge(service=service, options=options)
            return driver