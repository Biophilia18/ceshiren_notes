"""
# -*- coding: utf-8 -*-
@File    : add_member_page.py
@Author  : admin1
@Date    : 2025/7/14 15:21
@Description : 
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.page_object.manual_input_page import ManualInputPage
from project_wechat_app_automatic.page_object.wework_app import WeworkApp


class AddMemberPage(WeworkApp):
    __BTN_MANUAL_INPUT = AppiumBy.XPATH, "//*[@text='手动输入添加']"

    @allure.step("跳转到手动添加成员页面")
    def goto_manual_input(self):
        '''跳转手动添加成员页面'''
        # 点击手动输入跳转
        # self.driver.find_element(self.__BTN_MANUAL_INPUT).click()
        self.find_and_click(*self.__BTN_MANUAL_INPUT)
        return ManualInputPage(self.driver)

    @allure.step("获取 toast 文本")
    def get_toast_text(self):
        '''获取toast文本'''
        toast_tips = self.get_toast_tips()
        return toast_tips
