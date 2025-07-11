"""
# -*- coding: utf-8 -*-
@File    : login_page.py
@Author  : admin1
@Date    : 2025/7/10 15:38
@Description : 
"""
import time

import yaml

from project_wechat_web_automatic.pages.base_page import BasePage
from project_wechat_web_automatic.utilities.log_utli import logger


class LoginPage(BasePage):
    """登录页面"""
    _BASE_URL = 'https://work.weixin.qq.com/wework_admin/frame'
    def login(self):
        # 登录
        logger.info("扫码登录中。。。")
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
        from project_wechat_web_automatic.pages.home_page import HomePage
        return HomePage(self.driver)