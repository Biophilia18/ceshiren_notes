"""
# -*- coding: utf-8 -*-
@File    : manual_input_page.py
@Author  : admin1
@Date    : 2025/7/14 15:22
@Description : 
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.page_object.wework_app import WeworkApp


class ManualInputPage(WeworkApp):
    __BTN_NAME = AppiumBy.XPATH, "//*[@text='姓名']/../*[@text='必填']"
    __BTN_PHONE = AppiumBy.XPATH, "//*[@text='手机']/..//*[@text='选填']"
    __BTN_MAIL = AppiumBy.XPATH, "//*[@text='邮箱']/../*[@text='选填']"
    # __BTN_MAIL = AppiumBy.XPATH, "//*[@text='企业邮箱']/../*[@text='必填']"
    __BTN_SAVE = AppiumBy.XPATH, "//*[@text='保存']"

    @allure.step("快捷输入成员信息")
    def quick_input_member(self, username, mobile, email):
        '''快捷输入姓名电话邮箱 '''
        # 4.输入姓名，手机号，点击保存按钮
        # self.driver.find_element().send_keys(username)
        # self.driver.find_element().send_keys(mobile)
        # # self.driver.find_element(AppiumBy.XPATH, "//*[@text='邮箱']/..//*[@text='选填']").send_keys(email)
        # self.driver.find_element().send_keys(email)
        self.find_and_sendkeys(*self.__BTN_NAME, username)
        self.find_and_sendkeys(*self.__BTN_PHONE, mobile)
        self.find_and_sendkeys(*self.__BTN_MAIL, email)
        self.swipe_find(*self.__BTN_SAVE).click()
        # self.find_and_click((*self.__BTN_SAVE))
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='保存']").click()
        from project_wechat_app_automatic.page_object.add_member_page import AddMemberPage
        return AddMemberPage(self.driver)
