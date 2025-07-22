"""
# -*- coding: utf-8 -*-
@File    : test_wework_flow.py
@Author  : admin1
@Date    : 2025/7/14 13:31
@Description : 
"""
import logging
import time

from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from faker import Faker
from selenium.common import NoSuchElementException

from project_wechat_app_automatic.utils.log_util import logger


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
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='通讯录']").click()
        # 2.点击添加成员按钮
        # 成员多了以后需要滑动屏幕才能找到
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        self.swipe_find(AppiumBy.XPATH, "//*[@text='添加成员']").click()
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

    def test_serach_contact(self):
        serach_name = '江帆'
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='通讯录']").click()
        self.driver.find_element(
            AppiumBy.XPATH,
            "//*[contains(@resource-id,'com.tencent.wework:id/n1z')]").click()
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='搜索']").send_keys(serach_name)
        time.sleep(0.1)
        self.driver.find_element(
            AppiumBy.XPATH,
            "//*[contains(@resource-id,'com.tencent.wework:id/knz')]").click()

    def swipe_window(self):
        # 滑动屏幕
        # 获取设备尺寸
        size = self.driver.get_window_size()  # {'width':900,'height':1600}
        width = size.get("width")
        height = size.get("height")
        # 获取滑动操作的起始点
        strt_x = width * 0.5
        strt_y = height * 0.8
        end_x = width * 0.5
        end_y = height * 0.2
        self.driver.swipe(strt_x, strt_y, end_x, end_y, duration=1000)

    def swipe_find(self, by, value, max_attemp=5):
        '''
        滑动查找文本，没找到滑动一次，最懂滑动5次，找到就返回元素，超出次数抛出异常
        :param text: 要查找的文本
        :param max_attemp: 最多滑动次数
        :return:
        '''
        self.driver.implicitly_wait(1)
        for n in range(max_attemp):
            try:
                ele = self.driver.find_element(by, value)
                print("找到元素")
                self.driver.implicitly_wait(15)
                return ele
            except Exception as e:
                print("没找到元素，开始滑动")
                print(f"滑动第{n + 1}次")
                self.swipe_window()
        self.driver.implicitly_wait(15)
        raise NoSuchElementException(f"滑动之后，未找到元素:{by},{value}")

    def test_delete_contact(self):
        # 点击通讯录
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='通讯录']").click()
        time.sleep(0.1)

        self.swipe_find(
            AppiumBy.XPATH,
            ".//android.view.ViewGroup[contains(@resource-id,'com.tencent.wework:id/ku0')]//*[@text='张洁']"
        ).click()
        time.sleep(0.1)
        self.driver.find_element(
            AppiumBy.XPATH,
            "//*[contains(@resource-id,'com.tencent.wework:id/n1o')]"
        ).click()
        time.sleep(0.1)
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='编辑成员']").click()
        time.sleep(0.1)
        self.swipe_find(AppiumBy.XPATH, "//*[@text='删除成员']").click()
        time.sleep(0.1)
        self.swipe_find(AppiumBy.XPATH, "//*[@text='删除']").click()

    # abandoned func，hard to get list
    # def extract_current_page_all_member(self):
    #     """提取当前页面所有成员名字"""
    #     logger.info(f"开始提取当前页成员")
    #     member_list = []
    #     try:
    #         # 定位recyclerview
    #         logger.info("开始定位recycview")
    #         recycle_view = self.driver.find_element(AppiumBy.ID,"com.tencent.wework:id/kdn")
    #         logger.info("开始定位recycview下的单个成员容器")
    #         member_container = recycle_view.find_elements(
    #             AppiumBy.XPATH,
    #             ".//android.view.ViewGroup[contains(@resource-id,'com.tencent.wework:id/ku0')]"
    #         )
    #         logger.info(f"查找到 {len(member_container)} 个成员容器")
    #
    #         for index, container in enumerate(member_container):
    #             # cannot unpack non-iterable WebElement object,需要使用enumerat枚举
    #             try:
    #                 logger.info("开始定位每个容器的基本信息：")
    #                 name_element = container.find_element(
    #                     AppiumBy.XPATH, ".//android.widget.TextView"
    #                 )
    #                 name = name_element.text
    #                 if not name:
    #                     continue
    #                 member_info = {
    #                     "index":index,
    #                     "name":name,
    #                     "element":container
    #                 }
    #                 member_list.append(member_info)
    #                 time.sleep(0.3)
    #             except NoSuchElementException:
    #                 logger.warning(f"索引{index}的成员信息不完整，已跳过")
    #                 continue
    #     except Exception as e:
    #         logger.error(f"提取成员失败：{str(e)}")
    #     logger.info(f"当前页提取到{len(member_list)}个成员")
    #     return member_list
    #
    # def get_all_member_list(self,max_attempt=5):
    #     logger.info(f"开始获取所有成员列表")
    #     all_member = []
    #     attempt = 0
    #     while attempt < max_attempt:
    #         # 获取当前屏幕成员
    #         logger.info(f"第{attempt+1}次尝试")
    #         current_member = self.extract_current_page_all_member()
    #         # 检查新成员
    #         new_members = [m for m in current_member if m not in current_member]
    #         if new_members:
    #             all_member.extend(new_members)
    #             logger.info(f"添加{len(new_members)}个成员到列表")
    #         else:
    #             logger.info(f"当前页未发现成员")
    #         # 在recycleview的rect范围内滑动
    #         self.scrow_for_recycleview()
    #         time.sleep(1.5)
    #         attempt += 1
    #         # 到达底部
    #         if not current_member:
    #             logger.info(f"到达底部停止滑动")
    #             break
    #     logger.info(f"一共获取 {len(all_member)} 名成员")
    #     return all_member
    #
    # def scrow_for_recycleview(self):
    #     """recyleview专用滑动操作"""
    #     try:
    #         recycle_view = self.driver.find_element(
    #             AppiumBy.ID,"com.tencent.wework:id/kdn"
    #         )
    #         rect = recycle_view.rect
    #         start_x = rect['x'] + rect['width'] / 2
    #         start_y = rect['y'] + rect['height'] * 0.8
    #         end_y = rect['y'] + rect['height'] * 0.2
    #         self.driver.swipe(start_x,start_y,start_x,end_y,800)
    #         logger.info(f"移动recyview")
    #     except Exception as e:
    #         logger.error(f"滚动失败：{str(e)}")
    #         window_size = self.driver.get_window_size()
    #         self.driver.swipe(
    #             window_size['width'] * 0.5,
    #             window_size['height'] * 0.8,
    #             window_size['width'] * 0.5,
    #             window_size['height'] * 0.2,
    #             800
    #         )
