import pytest
import yaml
from utils.config import Config
from utils.request_util import RequestUtil

@pytest.fixture(scope="session", autouse=True)
def init_env():
    """初始化测试环境"""
    Config.load_config()

@pytest.fixture(scope="class")
def api_client():
    """API客户端"""
    return RequestUtil()

@pytest.fixture(scope="session")
def get_token():
    request = RequestUtil()
    login_endpoint = '/auths/login'
    response = request.send_request("POST", login_endpoint, json={"username": "root", "password": "6a1c3b4119200a13866b0dabf30d8835","mode":"login"})
    token = response.json()['results']['token']   
    yield token
