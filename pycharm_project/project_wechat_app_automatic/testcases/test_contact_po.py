"""
# -*- coding: utf-8 -*-
@File    : test_contact_po.py
@Author  : admin1
@Date    : 2025/7/14 15:26
@Description : 
"""
import allure
from faker import Faker

from project_wechat_app_automatic.page_object.wework_app import WeworkApp


@allure.feature("企业微信手机端添加联系人操作")
class TestContact:
    def setup_method(self):
        self.app = WeworkApp().start()
        self.main = self.app.goto_main_page()

    # self.faker = Faker('zh_CN')
    # self.username = self.faker.name()
    # self.mobile = self.faker.phone_number()
    # self.email = self.faker.email()

    def teardown_method(self):
        self.app.stop()

    def test_add_member(self):
        faker = Faker('zh_CN')
        username = faker.name()
        mobile = faker.phone_number()
        # email = faker.email()
        email = 'ceshi'
        tips = self.main.goto_contact_page(). \
            goto_add_member_page(). \
            goto_manual_input(). \
            quick_input_member(username, mobile, email). \
            get_toast_text()
        assert tips == "添加成功"
    def test_delete_member(self):
        pass