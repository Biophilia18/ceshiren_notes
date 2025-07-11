"""
# -*- coding: utf-8 -*-
@File    : base_page.py
@Author  : admin1
@Date    : 2025/7/9 21:37
@Description : 
"""
import time

from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait

from project_wechat_web_automatic.utilities.log_utli import logger


class BasePage:
    _BASE_URL = ''

    def __init__(self, driver: WebDriver = None):
        if driver:
            self.driver = driver
        else:
            self.driver = webdriver.Chrome()
            self.driver.implicitly_wait(10)
            self.driver.maximize_window()
        if not self.driver.current_url.startswith("http"):
            self.driver.get(self._BASE_URL)

    def do_find(self, locator: tuple, timeout=10) -> WebElement:
        logger.debug(f"->> 开始定位元素 | Locator：{locator}")
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator), f"元素定位失败:{locator}"
        )
        logger.debug(f"[ok] 元素定位成功 | Tag：{element.tag_name} | Text：{element.text[:20]}")  # 截取前20字符防日志过长
        return element

    def do_finds(self, locator: tuple, timeout=10) -> list[WebElement]:
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator), f"元素定位失败:{locator}"
        )

    def save_screenshots(self, name=None):
        if not name:
            name = f"screenshot_{int(time.time())}"
        self.driver.save_screenshot(f"{name}.png")

    def get_toast_text(self, locator: tuple, max_attemps: int = 3) -> str:
        for attemp in range(max_attemps):
            try:

                element = WebDriverWait(self.driver, 3).until(
                    EC.visibility_of_element_located(locator)
                )
                logger.info(f"获取到的弹窗信息：{element.text}")
                return element.text
            except Exception:
                if attemp == max_attemps - 1:
                    print("未捕获到弹窗！")
        return ""
    def do_exit(self):
        self.driver.quit()