import pytest
from utils.request_util import RequestUtil
from utils.assert_util import AssertUtil
import yaml

class TestUserAPI:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.request = RequestUtil()
        self.loginUrl = "/auths/login"
        self.getUserInfoUrl = "/auths/getUserInfo"
    
    def test_login(self):
        """
        登录
        """
        response = self.request.send_request("post", self.loginUrl,json={
            "username": "root",
            "password": "6a1c3b4119200a13866b0dabf30d8835",
            "mode":"login"
        })
        
        # 断言
        AssertUtil.assert_status_code(response, 200)
        AssertUtil.assert_json_key(response, "results")
        AssertUtil.assert_response_time(response, 5)
    
    def test_getUserInfo(self,get_token):
        response = self.request.send_request("get", self.getUserInfoUrl,headers={
            "Auth_token": get_token
        })
        AssertUtil.assert_status_code(response, 200)
        AssertUtil.assert_json_value(response, "message", "成功")
        AssertUtil.assert_response_time(response, 5)
    
 