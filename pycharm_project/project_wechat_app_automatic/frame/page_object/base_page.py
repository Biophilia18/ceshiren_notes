"""
# -*- coding: utf-8 -*-
@File    : base_page.py
@Author  : admin1
@Date    : 2025/7/14 15:38
@Description : 
"""
from appium.webdriver.webdriver import WebDriver


class BasePage:
    def __init__(self,driver: WebDriver=None):
        self.driver = driver