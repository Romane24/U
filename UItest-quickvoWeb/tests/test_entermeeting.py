import time
def test_successful_entermeeting(home_page):
    home_page.输入用户名("1234")
    home_page.输入昵称("admin")
    home_page.下一步()
    home_page.输入房间号("8848")
    home_page.打开摄像头()
    home_page.打开麦克风()
    home_page.加入会议()
    

    


