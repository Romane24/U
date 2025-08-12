import logging
import os
from logging.handlers import RotatingFileHandler

def init_logger(log_dir="logs", log_file="api_test.log"):
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    logger = logging.getLogger("api_test")
    logger.setLevel(logging.DEBUG)
    
    # 文件处理器 - 按大小滚动
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, log_file),
        maxBytes=1024*1024*10,  # 10MB
        backupCount=5,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    
    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # 格式化
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

logger = init_logger()