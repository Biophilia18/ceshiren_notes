"""
# -*- coding: utf-8 -*-
@File    : member_info_edit_page.py
@Author  : admin1
@Date    : 2025/7/16 10:50
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.page_object.wework_app import WeworkApp


class MemberInfoEdit(WeworkApp):
    __BTN_EDIT = AppiumBy.XPATH, "//*[@text='编辑成员']"
    __BTN_DELETE = AppiumBy.XPATH, "//*[@text='删除成员']"
    __BTN_DELETE_CONFIRM = AppiumBy.XPATH, "//*[@text='删除']"
    def delete_contact(self):

        self.wait_ele_2b_clicked(*self.__BTN_EDIT).click()
        self.wait_ele_2b_clicked(*self.__BTN_DELETE).click()
        self.swipe_find(*self.__BTN_DELETE).click()
        self.wait_ele_2b_clicked(*self.__BTN_DELETE_CONFIRM).click()



        # time.sleep(0.1)
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='编辑成员']").click()
        # time.sleep(0.1)
        # self.swipe_find(AppiumBy.XPATH, "//*[@text='删除成员']").click()
        # time.sleep(0.1)
        # self.swipe_find(AppiumBy.XPATH, "//*[@text='删除']").click()