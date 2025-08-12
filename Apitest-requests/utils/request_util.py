import requests
from utils.logger import logger
from utils.config import Config

class RequestUtil:
  def __init__(self):  
    self.session = requests.session()
    self.base_url = Config.get_base_url()
    self.timeout = Config.get_timeout()
  
  def send_request(self,method,url,**kwargs):
     """
        发送HTTP请求
        :param method: 请求方法 (get/post/put/delete)
        :param url: 请求URL
        :param kwargs: 其他requests参数
        :return: 响应对象
     """
     full_url = self.base_url + url

     #记录请求日志
     logger.info(f"请求方法：{method}")
     logger.info(f"请求URL：{full_url}")
     if 'json' in kwargs:
       logger.info(f"请求参数：{kwargs['json']}")
     elif 'data' in kwargs:
       logger.info(f"请求参数：{kwargs['data']}")
     if 'params' in kwargs:
       logger.info(f"请求参数：{kwargs['params']}")
     if 'headers' in kwargs:
       logger.info(f"请求头：{kwargs['headers']}")
     
     try:
       response = self.session.request(
           method=method,
           url=full_url,
           timeout=self.timeout,
           **kwargs
       )

       #日志记录相应日志
       logger.info(f"响应状态码：{response.status_code}")
       logger.info(f"响应内容：{response.text}")

       return response
     except Exception as e:
       logger.error(f'请求发生异常:{str(e)}')
       raise
     