"""
# -*- coding: utf-8 -*-
@File    : wework_app.py
@Author  : admin1
@Date    : 2025/7/14 15:15
@Description : 
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException

from project_wechat_app_automatic.page_object.base_page import BasePage
from appium import webdriver
from appium.options.common import AppiumOptions


class WeworkApp(BasePage):
    def start(self):
        '''启动app'''
        # 设置capability
        caps = {
            "platformName": "Android",  # 设置平台
            "appium:automationName": "uiautomator2",  # 设置appium驱动
            "appium:deviceName": "127.0.0.1:7555",  # 被测移动设备名称adb devices获取
            "appium:appPackage": "com.tencent.wework",  # adb logcat ActivityManageer:I | findstr "cmp"获取包名和启动页面activity
            "appium:appActivity": ".launch.LaunchSplashActivity",
            "appium:noReset": True,  # 不请空缓存 保存登录状态
            "appium:forceAppLaunch": True  # 每条用例执行前强制重启从首页开始
        }
        # 加载caps
        options = AppiumOptions().load_capabilities(caps)
        # 初始化driver
        self.driver = webdriver.Remote(
            "http://127.0.0.1:4723",
            options=options
        )
        # 设置全局隐式等待
        self.driver.implicitly_wait(15)

        return self
    def stop(self):
        '''关闭app'''
        self.driver.quit()

    @allure.step("进入 app 首页")
    def goto_main_page(self):
        '''进入app首页'''

        from project_wechat_app_automatic.page_object.main_page import MainPage
        return MainPage(self.driver)
    # def swipe_find(self, text, max_attemp=5):
    #     '''
    #     滑动查找文本，没找到滑动一次，最懂滑动5次，找到就返回元素，超出次数抛出异常
    #     :param text: 要查找的文本
    #     :param max_attemp: 最多滑动次数
    #     :return:
    #     '''
    #     self.driver.implicitly_wait(1)
    #     for  n in range(max_attemp):
    #         try:
    #             ele = self.driver.find_element(AppiumBy.XPATH, f"//*[@text='{text}']")
    #             print("找到元素")
    #             self.driver.implicitly_wait(15)
    #             return ele
    #         except Exception as e:
    #             print("没找到元素，开始滑动")
    #             print(f"滑动第{n+1}次")
    #             self.swipe_window()
    #     self.driver.implicitly_wait(15)
    #     raise NoSuchElementException(f"滑动之后，未找到 {text} 元素")
    # def swipe_window(self):
    #     # 滑动屏幕
    #     # 获取设备尺寸
    #     size = self.driver.get_window_size() # {'width':900,'height':1600}
    #     width = size.get("width")
    #     height = size.get("height")
    #     # 获取滑动操作的起始点
    #     strt_x = width * 0.5
    #     strt_y = height * 0.8
    #     end_x = width * 0.5
    #     end_y = height * 0.2
    #     self.driver.swipe(strt_x,strt_y,end_x,end_y,duration=1000)