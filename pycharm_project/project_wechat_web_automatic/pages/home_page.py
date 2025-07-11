"""
# -*- coding: utf-8 -*-
@File    : home_page.py
@Author  : admin1
@Date    : 2025/7/9 21:43
@Description : 
"""
import time

import yaml
from selenium.webdriver.common.by import By

from project_wechat_web_automatic.pages.base_page import BasePage
from project_wechat_web_automatic.pages.contact_page import ContactPage
from project_wechat_web_automatic.utilities.log_utli import logger


class HomePage(BasePage):
    """主页"""
    __BTN_ADD_MEMBER = By.LINK_TEXT, "添加成员"
    def click_add_member_btn(self):
        """点击添加成员"""
        logger.info("点击添加成员按钮")
        self.do_find(self.__BTN_ADD_MEMBER).click()
        from project_wechat_web_automatic.pages.member_page import MemberPage
        return MemberPage(self.driver)





    # def login(self):
    #     '''
    #     登录账号，进入首页
    #     :return:
    #     '''
    #     self.driver.get("https://work.weixin.qq.com/wework_admin/frame")
    #     with open(r"E:\FileMgr\ceshiren\pycharm_project\project_wechat_web_automatic\cookies.yaml",
    #               "r", encoding="utf-8") as f:
    #         cookies = yaml.safe_load(f)
    #     # print(f"读出来的cookie信息为：{cookies}")
    #     # 加载cookie信息
    #     for ck in cookies:
    #         try:
    #             self.driver.add_cookie(ck)
    #         except Exception as e:
    #             print(e)
    #     time.sleep(3)
    #     self.driver.get("https://work.weixin.qq.com/wework_admin/frame")
    #     return self
    #
    # def goto_contact_page(self):
    #     '''
    #     点击通讯录按钮，跳转通讯录界面
    #     :return:
    #     '''
    #     BTN_CONTACT = By.ID, "menu_contacts"
    #     self.driver.find_element(*BTN_CONTACT).click()
    #
    #     return ContactPage(self.driver)
