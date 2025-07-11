"""
# -*- coding: utf-8 -*-
@File    : get_login_cookie.py
@Author  : admin1
@Date    : 2025/7/9 16:50
@Description : 
"""
import subprocess
import time

import yaml
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


class TestLog:
    def setup_class(self):
        """前置处理"""
        # 获取浏览器版本
        # chrom_version = subprocess.getoutput(
        #     r'reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" /v version')
        # print(chrom_version)
        # service = Service(executable_path="./webdriver/chromedriver.exe")
        # self.driver = webdriver.Chrome(service=service)
        self.driver = webdriver.Chrome()

    def teardown_class(self):
        self.driver.quit()

    def test_save_cookies(self):
        self.driver.get("https://work.weixin.qq.com/wework_admin/loginpage_wx?from=myhome")
        time.sleep(10)
        cookies = self.driver.get_cookies()
        with open("cookies.yaml", "w") as f:
            yaml.safe_dump(cookies, f)
        print("cookies are saved!")
