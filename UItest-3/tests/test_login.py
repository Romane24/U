def test_successful_login(login_page):
    """测试成功登录"""
    login_page.login("smy112800", "smy112800")
    assert "登录成功" in login_page.get_success_message()
    # 这里应该有断言验证登录成功
    
def test_failed_login(login_page):
    """测试失败登录"""
    login_page.login("wronguser", "wrongpass")
    assert "账号或密码错误" in login_page.get_error_message()

