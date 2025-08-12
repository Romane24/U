import time
def test_articke_publish(login_page, home_page,read_page):
    """测试发布成功"""
    login_page.login("smy112800", "smy112800")
    home_page.enter_readblock()
    assert read_page.is_article_present()
    time.sleep(3)
    read_page.click_article()
    