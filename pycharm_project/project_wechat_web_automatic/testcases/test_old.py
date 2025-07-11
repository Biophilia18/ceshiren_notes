"""
# -*- coding: utf-8 -*-
@File    : test_old.py
@Author  : admin1
@Date    : 2025/7/10 14:22
@Description : 
"""
import time
import yaml
from faker import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestOld:
    def setup_class(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.maximize_window()
        self.faker = Faker("zh_CN")

        # 登录
        self.driver.get("https://work.weixin.qq.com/wework_admin/frame")
        with open("../cookies.yaml", "r", encoding="utf-8") as f:
            cookies = yaml.safe_load(f)
        # print(f"读出来的cookie信息为：{cookies}")
        # 加载cookie信息
        for ck in cookies:
            try:
                self.driver.add_cookie(ck)
            except Exception as e:
                print(e)
        time.sleep(3)
        self.driver.get("https://work.weixin.qq.com/wework_admin/frame")

    def teardown_class(self):
        time.sleep(3)
        self.driver.quit()

    def test_add_member_old(self):
        username = self.faker.name()
        uid = self.faker.uuid4()
        mobile = self.faker.phone_number()
        # 点击添加成员
        self.driver.find_element(By.LINK_TEXT, "添加成员").click()
        # 填写详细资料
        self.driver.find_element(By.ID, "username").send_keys(username)
        self.driver.find_element(By.ID, "memberAdd_acctid").send_keys(uid)
        self.driver.find_element(By.ID, "memberAdd_phone").send_keys(mobile)
        self.driver.find_element(By.CSS_SELECTOR, ".qui_btn.ww_btn.js_btn_save").click()
        # 断言 -获取保存消息弹窗
        tips_loc = By.ID, 'js_tips'
        WebDriverWait(self.driver,10,2).until(
            expected_conditions.visibility_of_element_located(tips_loc)
        )
        tips_text = self.driver.find_element(*tips_loc).text
        assert tips_text == "保存成功"


