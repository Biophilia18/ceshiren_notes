"""
# -*- coding: utf-8 -*-
@File    : test_contact_po.py
@Author  : admin1
@Date    : 2025/7/14 15:26
@Description : 
"""
import allure
import pytest
from faker import Faker

from project_wechat_app_automatic.page_object.wework_app import WeworkApp
from project_wechat_app_automatic.utils.utils import load_test_data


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
    @pytest.mark.parametrize(
        "test_data",
        load_test_data(r'../utils/test_member_data.yaml'),
        ids=lambda data: f"添加成员_{data['username']}"  # 为每个测试用例生成可读名称
    )
    def test_add_member(self,test_data):
        username = test_data["username"]
        mobile = test_data["phone"]
        email = test_data["email"]
        expected = test_data["expected"]
        # faker = Faker('zh_CN')
        # username = faker.name()
        # mobile = faker.phone_number()[:11]
        # # email = faker.email()
        # email = 'ceshi'
        tips = self.main.goto_contact_page(). \
            goto_add_member_page(). \
            goto_manual_input(). \
            quick_input_member(username, mobile, email). \
            get_toast_text()
        assert tips == expected, f"预期：{expected},实际：{tips}"
    def test_delete_member(self):
        self.main.goto_contact_page().\
            get_name_info('罗伟').\
            clcik_edit_option().\
            delete_contact()