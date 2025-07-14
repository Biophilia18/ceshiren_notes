"""
# -*- coding: utf-8 -*-
@File    : contact_page.py
@Author  : admin1
@Date    : 2025/7/14 15:19
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.frame.page_object.add_member_page import AddMemberPage
from project_wechat_app_automatic.frame.page_object.wework_app import WeworkApp


class ContactPage(WeworkApp):
    def goto_add_member_page(self):
        '''跳转添加成员页面'''
        # 点击添加成员按钮
        self.swipe_find("添加成员").click()
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        return AddMemberPage(self.driver)
