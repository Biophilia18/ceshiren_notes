"""
# -*- coding: utf-8 -*-
@File    : wework_add.py
@Author  : admin1
@Date    : 2025/7/9 16:32
@Description : 
"""
from selenium import webdriver


class TestWework:
    def setup_class(self):
        # selenium 4.x版本以上的selenium可以自动下载配置和浏览器版本对应的driver
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)
        self.driver.get("https://work.weixin.gg.com/wework_admin/frame#index")
        self.driver.maximize_window()
        # service = Service(executeable_path="./path/drver")
        # self.driver = webdriver.Chrome(service=service)

    def teardown_class(self):
        self.driver.quit()
