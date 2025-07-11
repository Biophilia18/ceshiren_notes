"""
# -*- coding: utf-8 -*-
@File    : member_page.py
@Author  : admin1
@Date    : 2025/7/9 21:45
@Description : 
"""
import time
from selenium.webdriver.common.by import By
from project_wechat_web_automatic.pages.base_page import BasePage
from project_wechat_web_automatic.utilities.log_utli import logger


class MemberPage(BasePage):
    """填写成员信息页面"""
    __INPUT_USERNAME = (By.ID, "username")
    __INPUT_MID = (By.ID, "memberAdd_acctid")
    __INPUT_MOBILE = (By.ID, "memberAdd_phone")
    __BTN_SAVE = (By.CSS_SELECTOR, ".qui_btn.ww_btn.js_btn_save")
    def fill_in_infos(self,username, addid, mobile):
        logger.info("填写成员信息")
        """填写信息，用户名，id,手机，点击保存"""
        logger.info(f" 填写用户信息 | 用户名：{username} | ID：{addid} | 手机：{mobile}")
        self.do_find(self.__INPUT_USERNAME).send_keys(username)
        self.do_find(self.__INPUT_MID).send_keys(addid)
        self.do_find(self.__INPUT_MOBILE).send_keys(mobile)
        self.do_find(self.__BTN_SAVE).click()

        from project_wechat_web_automatic.pages.contact_page import ContactPage
        return ContactPage(self.driver)
# class AddMemberPage(BasePage):
#     __INPUT_USERNAME = (By.ID, "username")
#     __INPUT_ADDID = (By.ID, "memberAdd_acctid")
#     __INPUT_MOBILE = (By.ID, "memberAdd_phone")
#     __BTN_SAVE = (By.CSS_SELECTOR, ".qui_btn.ww_btn.js_btn_save")
#
#     def input_member_infos(self, username, uid, mobile):
#         '''
#         输入成员信息，跳转通讯录页面
#         :param username:
#         :param uid:
#         :param mobile:
#         :return:
#         '''
#         self.driver.find_element(By.ID, "username").send_keys(username)
#         self.driver.find_element(By.ID, "memberAdd_acctid").send_keys(uid)
#         self.driver.find_element(By.ID, "memberAdd_phone").send_keys(mobile)
#         self.driver.find_element(By.ID, ".qui_btn.ww_btn.js_btn_save").click()
#
#         time.sleep(2)
#         return ContactPage(self.driver)
