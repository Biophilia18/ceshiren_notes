"""
# -*- coding: utf-8 -*-
@File    : contact_page.py
@Author  : admin1
@Date    : 2025/7/14 15:19
@Description : 
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import NoSuchElementException

from project_wechat_app_automatic.page_object.add_member_page import AddMemberPage
from project_wechat_app_automatic.page_object.wework_app import WeworkApp
from project_wechat_app_automatic.utils.log_util import logger


class ContactPage(WeworkApp):
    __MEMBER_CNT = AppiumBy.XPATH, "//android.widget.TextView[contains(@text, '共')]"
    @allure.step("跳转到添加成员界面")
    def goto_add_member_page(self):
        '''跳转添加成员页面'''
        # 点击添加成员按钮
        self.swipe_find(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        # self.driver.find_element(AppiumBy.XPATH, "//*[@text='添加成员']").click()
        return AddMemberPage(self.driver)

    def get_member_count(self):
        """获取通讯录最低端显示的通讯录总人数"""
        try:
            ret_text = self.find_ele(*self.__MEMBER_CNT).text
            import re
            match = re.search(r'共(\d+)人',ret_text)
            return int(match.group(1)) if match else 0
        except NoSuchElementException:
            logger.warning(f"未找到通讯录人数统计信息")
            return 0
    def get_name_info(self, name):
        self.swipe_find(AppiumBy.XPATH,f"//*[@text='{name}']").click()
        from project_wechat_app_automatic.page_object.member_info_page import MemberInfoPage
        return MemberInfoPage(self.driver)
