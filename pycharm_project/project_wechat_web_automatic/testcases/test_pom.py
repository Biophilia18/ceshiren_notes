"""
# -*- coding: utf-8 -*-
@File    : test_pom.py
@Author  : admin1
@Date    : 2025/7/10 15:35
@Description : 
"""
from faker import Faker

from project_wechat_web_automatic.pages.login_page import LoginPage


class TestWework:
    def setup_class(self):
        # 登录
        self.main = LoginPage()
        self.fake = Faker('zh_CN')
        self.username = self.fake.name()
        self.addid = self.fake.ssn()
        self.mobile = self.fake.phone_number()[:11]

    def teardown_class(self):
        self.main.do_exit()

    def test_add_member_pom(self):
        # 点击添加成员
        # 填写详细资料
        # 断言
        # 链式调用

        ret = self.main.login().\
            click_add_member_btn().\
            fill_in_infos(self.username,self.addid,self.mobile).\
            get_popout_msg()
        assert ret == "保存成功"