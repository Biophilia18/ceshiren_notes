"""
# -*- coding: utf-8 -*-
@File    : contact_page.py
@Author  : admin1
@Date    : 2025/7/9 21:46
@Description : 
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from project_wechat_web_automatic.pages.base_page import BasePage
from project_wechat_web_automatic.utilities.log_utli import logger


class ContactPage(BasePage):
    """通讯录列表页面"""
    __TIPS = By.ID, 'js_tips'

    def get_popout_msg(self):
        """获取冒泡消息"""
        return self.get_toast_text(self.__TIPS)













    def goto_add_member_page(self):
        '''
        点击添加成员按钮，跳转添加成员页面
        :return:
        '''
        # WebDriverWait(self.driver, 10).until(
        #     expected_conditions.visibility_of_element_located((By.ID, "member_list"))
        # )
        self.driver.find_element(By.CSS_SELECTOR, ".qui_btn.ww_btn.js_add_member").click()
        from project_wechat_web_automatic.pages.member_page import AddMemberPage
        return AddMemberPage(self.driver)

    def get_contac_member_list(self):
        '''
        获取通讯录列表
        :return:
        '''
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located((By.ID, "member_list"))
        )
        names = self.driver.find_elements(By.CSS_SELECTOR, ".member_coLRight_memberTable_td:nth-child(2)")
        nl = [n.text for n in names]
        return nl
