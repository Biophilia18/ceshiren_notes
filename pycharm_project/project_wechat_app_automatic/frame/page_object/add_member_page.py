"""
# -*- coding: utf-8 -*-
@File    : add_member_page.py
@Author  : admin1
@Date    : 2025/7/14 15:21
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.frame.page_object.manual_input_page import ManualInputPage
from project_wechat_app_automatic.frame.page_object.wework_app import WeworkApp


class AddMemberPage(WeworkApp):
    def goto_manual_input(self):
        '''跳转手动添加成员页面'''
        # 点击手动输入跳转
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='手动输入添加']").click()
        return ManualInputPage(self.driver)
    def get_toast_text(self):
        '''获取toast文本'''
        toast_tips = self.driver.find_element(AppiumBy.XPATH, "//*[@class='android.widget.Toast']").text

        return toast_tips