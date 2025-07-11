"""
# -*- coding: utf-8 -*-
@File    : test_add_member.py
@Author  : admin1
@Date    : 2025/7/9 21:49
@Description : 
"""
import pytest
from faker import Faker

from project_wechat_web_automatic.pages.home_page import MainPage
from selenium.webdriver.chrome.webdriver import WebDriver




class TestAddMember:
    def setup_class(self):
        self.main = MainPage()
        self.faker = Faker("zh_CN")
    def test_add_member_success(self):
        nm = self.faker.name()
        id = self.faker.uuid4()
        ph = self.faker.phone_number()
        print(f"测试数据：name:{nm},id:{id},ph:{ph}")

        nmlist = self.main.login().\
            goto_contact_page().\
            goto_add_member_page().\
            input_member_infos(nm,id,ph).\
            get_contac_member_list()
        assert nm in nmlist

