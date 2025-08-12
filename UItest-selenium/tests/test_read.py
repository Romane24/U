import time
import pytest
@pytest.fixture( params=[
    {'title':'测试标题1','summary':'测试标题1','content':'测试标题1','cover':r'D:\U\UItest-3\public\img\1111.jpg'},{
    'title':'测试标题2','summary':'测试标题2','content':'测试标题2','cover':r'D:\U\UItest-3\public\img\1111.jpg'
    }
])
def publish_data(request):
    return request.param
def test_articke_read(login_page, home_page,write_page,publish_data):
    """测试发布成功"""
    login_page.login("smy112800", "smy112800")
    home_page.enter_writeblock()
    write_page.fill_form(publish_data)
    time.sleep(2)
    assert write_page.click_publish()
    assert write_page.test_publish_article(publish_data) is not None
    