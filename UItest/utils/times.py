""" 获取时间戳 """
import time
import datetime
from functools import wraps


def timestamp():
  return time.time()

def dt_strftime(fmt='%Y%m'):
  return datetime.datetime.now().strftime(fmt)

def sleep(seconds=1.0):
  time.sleep(seconds)

def running_time(func):
  @wraps(func)
  def wrapper(*args, **kwargs):
    start = time.time()
    result = func(*args, **kwargs)
    end = time.time()
    print('running time: %.2f' % (end - start))
    return result
  return wrapper

if __name__ == '__main__':
  print(dt_strftime("%Y%m%d%H%M%S"))


