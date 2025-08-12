import time
import pytest
import yaml



def title_data():
    with open("../data/test_title.yaml", "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
        return data["titles"]
@pytest.mark.parametrize("publish_data", title_data())    
def test_articke_read(login_page, home_page,write_page,publish_data):
    """测试发布成功"""
    login_page.login("smy112800", "smy112800")
    home_page.enter_writeblock()
    write_page.fill_form(publish_data)
    time.sleep(2)
    assert write_page.click_publish()
    assert write_page.test_publish_article(publish_data) is not None
    