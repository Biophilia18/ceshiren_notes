"""
# -*- coding: utf-8 -*-
@File    : wework_app.py
@Author  : admin1
@Date    : 2025/7/14 15:15
@Description : 
"""
import allure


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
