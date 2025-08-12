from pages.base_page import BasePage
from appium.webdriver.common.mobileby import MobileBy

class ListPage(BasePage):
   add = (MobileBy.ID, 'com.meta.rtc_demo_android:id/btn_more')
   live = (MobileBy.ID, 'com.meta.rtc_demo_android:id/recycler')
   setting = (MobileBy.ID, 'com.meta.rtc_demo_android:id/navigation_setting')
   firstUsercall = (MobileBy.ID, 'com.meta.rtc_demo_android:id/iv_audio')
   firstUserVideo = (MobileBy.ID, 'com.meta.rtc_demo_android:id/iv_video')
   addfriend = (MobileBy.ID, 'com.meta.rtc_demo_android:id/tv_add_friend')
   meeting = (MobileBy.ID, 'com.meta.rtc_demo_android:id/tv_meeting')
   joinroom = (MobileBy.ID, 'com.meta.rtc_demo_android:id/tv_join_room')
   

   
   """ 添加好友 """
   def click_add(self):
       self.safe_click(self.add)

   """ 创建多人通话 """
   def click_meeting(self):
       self.safe_click(self.meeting)

   """ 加入多人通话 """
   def click_joinroom(self):
       self.safe_click(self.joinroom)
   """ 点击切换到直播列表 """
   def click_live(self):
       self.safe_click(self.live)
   """ 点击切换到设置 """
   def click_setting(self):
       self.safe_click(self.setting)

   """ 像列表中的第一个用户拨打视频电话 """
   def call_first_user(self):
       self.safe_click(self.firstUsercall)
   
   """ 像列表中的第一个用户拨打语音电话 """
   def video_first_user(self):
       self.safe_click(self.firstUserVideo)



       