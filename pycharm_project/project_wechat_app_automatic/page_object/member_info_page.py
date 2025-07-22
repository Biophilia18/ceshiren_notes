"""
# -*- coding: utf-8 -*-
@File    : member_info_page.py
@Author  : admin1
@Date    : 2025/7/16 10:49
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.page_object.wework_app import WeworkApp


class MemberInfoPage(WeworkApp):
    __BTN_EDIT_OPTION = AppiumBy.XPATH,"//*[contains(@resource-id,'com.tencent.wework:id/n1o')]"
    def clcik_edit_option(self):
        self.find_and_click(*self.__BTN_EDIT_OPTION)
        from project_wechat_app_automatic.page_object.member_info_edit_page import MemberInfoEdit
        return MemberInfoEdit(self.driver)