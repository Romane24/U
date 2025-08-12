#UI自动化测试框架中应该有一个文件嘴整体的目录进行管理
#在项目中的config目录创建conf.py文件,所有的目录配置信息写在这个文件里面.
import os
from selenium.webdriver.common.by import By
from utils.times import dt_strftime


class ConfigManager(object):
  #项目目录
  BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

  #页面元素目录
  ELEMENT_PATH = os.path.join(BASE_DIR, 'page_element')

  #报告文件
  REPORT_FILE = os.path.join(BASE_DIR, 'report', dt_strftime('%Y%m%d%H%M%S') + '.html')

  #元素定位的类型
  LOCATE_MODE = {
    'css':By.CSS_SELECTOR,
    'xpath':By.XPATH,
    'id':By.ID,
    'name':By.NAME,
    'class':By.CLASS_NAME
  }

#邮件信息
  EMAIL_INFO = {
  'username':'983481731@qq.com',
  'password':'QQ邮箱授权码',
  'smtp_host':'smtp.qq.com',
  'smtp_port':465,
               }

#收件人
  ADDRESSEE = ['983481731@qq.com']

  @property
  def log_file(self):
  #日志目录
     log_dir = os.path.join(self.BASE_DIR,'logs')
     if not os.path.exists(log_dir):
       os.makedirs(log_dir)
     return os.path.join(log_dir,'{}.log'.format(dt_strftime()))

  @property
  def ini_file(self):
    """配置文件"""
    ini_file = os.path.join(self.BASE_DIR,'config','conf.ini')
    if not os.path.exists(ini_file):
      raise FileNotFoundError(ini_file)
    return ini_file

cm = ConfigManager()

