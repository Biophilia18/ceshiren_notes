"""
# -*- coding: utf-8 -*-
@File    : main_page.py
@Author  : admin1
@Date    : 2025/7/14 15:18
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy


from project_wechat_app_automatic.frame.page_object.wework_app import WeworkApp


class MainPage(WeworkApp):
    def goto_contact_page(self):
        '''跳转通讯录页面'''
        # 1.点击通讯录
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='通讯录']").click()
        from project_wechat_app_automatic.frame.page_object.contact_page import ContactPage
        return ContactPage(self.driver)