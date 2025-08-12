import os
import yaml
from utils.logger import logger

class Config:
    _config = {}
    _env_config = {}
    
    @classmethod
    def load_config(cls, config_file="config/config.yaml", env_file="config/test_env.yaml"):
        """
        加载配置文件
        """
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                cls._config = yaml.safe_load(f)
            
            with open(env_file, "r", encoding="utf-8") as f:
                cls._env_config = yaml.safe_load(f)
            
            logger.info("配置文件加载成功")
        except Exception as e:
            logger.error(f"配置文件加载失败: {str(e)}")
            raise
    
    @classmethod
    def get_base_url(cls):
        """
        获取基础URL
        """
        print('问题打印--------------------------',cls._config)
        env = cls._config.get("env", "dev")
        return cls._env_config.get(env, {}).get("base_url", "")
    
    @classmethod
    def get_timeout(cls):
        """
        获取请求超时时间
        """
        return cls._config.get("timeout", 10)
    
    @classmethod
    def get_log_level(cls):
        """
        获取日志级别
        """
        return cls._config.get("log_level", "INFO")

# 初始化时加载配置
Config.load_config()