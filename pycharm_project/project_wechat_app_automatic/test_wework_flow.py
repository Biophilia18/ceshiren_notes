"""
# -*- coding: utf-8 -*-
@File    : test_wework_flow.py
@Author  : admin1
@Date    : 2025/7/14 13:31
@Description : 
"""
import time

from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from faker import Faker
from selenium.common import NoSuchElementException


class TestWeworkContact:

    def setup_method(self):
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
        self.faker = Faker('zh_CN')
        self.username = self.faker.name()
        self.mobile = self.faker.phone_number()
        self.email = self.faker.email()

    def teardonw_method(self):
        self.driver.quit()

    def test_add_contact(self):
        # 1.点击通讯录
        self.driver.find_element(AppiumBy.XPATH,"//*[@text='通讯录']").click()
        # 2.点击添加成员按钮
        # 成员多了以后需要滑动屏幕才能找到
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        self.swipe_find("添加成员").click()
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()

        # 3.点击手动输入添加按钮
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='手动输入添加']").click()
        # 4.输入姓名，手机号，点击保存按钮
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='姓名']/../*[@text='必填']").send_keys(self.username)
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='手机']/..//*[@text='选填']").send_keys(self.mobile)
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='邮箱']/..//*[@text='选填']").send_keys(self.email)
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='保存']").click()
        # 5.返回添加成员页面，展示toast提示信息【添加成功】
        # time.sleep(1)
        # print(self.driver.page_source)
        # 获取toast信息
        toast_msg = self.driver.find_element(AppiumBy.XPATH, "//*[@class='android.widget.Toast']").text
        assert toast_msg == "添加成功"

    def swipe_window(self):
        # 滑动屏幕
        # 获取设备尺寸
        size = self.driver.get_window_size() # {'width':900,'height':1600}
        width = size.get("width")
        height = size.get("height")
        # 获取滑动操作的起始点
        strt_x = width * 0.5
        strt_y = height * 0.8
        end_x = width * 0.5
        end_y = height * 0.2
        self.driver.swipe(strt_x,strt_y,end_x,end_y,duration=1000)
    def swipe_find(self, text, max_attemp=5):
        '''
        滑动查找文本，没找到滑动一次，最懂滑动5次，找到就返回元素，超出次数抛出异常
        :param text: 要查找的文本
        :param max_attemp: 最多滑动次数
        :return:
        '''
        self.driver.implicitly_wait(1)
        for  n in range(max_attemp):
            try:
                ele = self.driver.find_element(AppiumBy.XPATH, f"//*[@text='{text}]")
                print("找到元素")
                self.driver.implicitly_wait(15)
                return ele
            except Exception as e:
                print("没找到元素，开始滑动")
                print(f"滑动第{n+1}次")
                self.swipe_window()
        self.driver.implicitly_wait(15)
        raise NoSuchElementException(f"滑动之后，未找到 {text} 元素")
