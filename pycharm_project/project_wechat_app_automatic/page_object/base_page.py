"""
# -*- coding: utf-8 -*-
@File    : base_page.py
@Author  : admin1
@Date    : 2025/7/14 15:38
@Description : 
"""
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from selenium.common import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from project_wechat_app_automatic.utils.error_handler import handle_popup
from project_wechat_app_automatic.utils.log_util import logger
from project_wechat_app_automatic.utils.utils import Utils


class BasePage:
    def __init__(self, driver: WebDriver = None):
        self.driver = driver

    @handle_popup
    def find_ele(self, by, value):
        """
        查找单个元素
        :param by: 定位方式
        :param value: 元素定位表达式
        :return: 定位到的元素对象
        """
        logger.info(f"查找单个元素的定位: {by}, {value}")
        ele = self.driver.find_element(by, value)
        return ele

    @handle_popup
    def find_eles(self, by, value):
        """
        查找多个元素
        :param by: 定位方式
        :param value: 元素定位表达式
        :return: 定位到的元素列表
        """
        logger.info(f"查找多个元素的定位: {by}, {value}")
        eles = self.driver.find_elements(by, value)
        return eles

    def find_and_click(self, by, value):
        """
        查找元素并点击
        :param by: 定位方式
        :param value: 元素定位表达式
        :return:
        """
        logger.info(f"查找元素 {by},{value}并点击")
        self.driver.find_element(by, value).click()

    def find_and_sendkeys(self, by, value, text):
        """
        查找元素并输入内容
        :param by:  定位方式
        :param value:  元素表定位达式
        :param text: 输入的文本内容
        :return:
        """
        logger.info(f"查找元素 {by},{value} 并输入内容：{text}")
        self.driver.find_element(by, value).send_keys(text)

    def set_implicitly_time(self, time=1):
        """
        设置隐式等待时间，默认1秒
        :param time: 等待时间
        :return:
        """
        logger.info(f"设置隐式等待时间为：{time}")
        self.driver.implicitly_wait(time)

    def wait_ele_2b_located(self, by, value, timeout=10):
        """
        显示等待元素可以被定位
        :param by: 定位方式
        :param value:  元素定位表达式
        :param timeout:  等待时间
        :return: 定位到的元素
        """
        logger.info(f"显式等待 {by},{value}出现，等待时间为：{timeout}")
        ele = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((by, value))
        )
        return ele

    def wait_ele_2b_clicked(self, by, value, timeout=10):
        """
        显示等待元素可以被点击
        :param by: 定位方式
        :param value:  元素定位表达式
        :param timeout:  等待时间
        :return: 定位到的元素
        """
        logger.info(f"显示等待 {by},{value}出现，等待时间为：{timeout}")
        ele = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )
        return ele

    def wait_for_text(self, text, timeout=5):
        """
        等待指定文本出现
        :param text: 需要定位的文本
        :param timeout: 等待时间
        :return:
        """
        logger.info(f"显示等待文本 {text} 出现，等待时间为：{timeout}")
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda x: x.find_element(AppiumBy.XPATH, f"//*[@text='{text}']")
            )
            logger.info(f"元素 {text} 出现")
            return True
        except Exception as e:
            logger.info(f"元素 {text} 未出现，错误信息=> {e}")
            return False

    def swipe_window(self):
        """
        滑动窗口
        :return:
        """
        size = self.driver.get_window_size()
        logger.info(f"设备尺寸为：{size}")
        width = size.get("width")
        height = size.get("height")
        start_x = width / 2
        start_y = height * 0.8
        end_x = width / 2
        end_y = height * 0.2
        logger.info(f"滑动起始坐标为：{start_x},{start_y}.结束坐标为：{end_x},{end_y}")
        self.driver.swipe(start_x, start_y, end_x, end_y, 2000)

    def swipe_find(self, by, value, max=5):
        """
        滑动查找元素
        :param by: 定位方式
        :param value:  元素定位表达式
        :param max: 最大尝试次数
        :return:
        """
        self.driver.implicitly_wait(1)
        for n in range(max):
            try:
                ele = self.find_ele(by,value)
                logger.info(f"找到元素{ele}")
                self.driver.implicitly_wait(15)
                return ele
            except Exception:
                logger.info(f"没有找到元素，开始滑动查找")
                logger.info(f"滑动第{n + 1}次")
                self.swipe_window()
        self.driver.implicitly_wait(15)
        raise NoSuchElementException(f"滑动{max}次后，未找到元素：{by},{value}")

    def get_toast_tips(self):
        """获取toast弹窗文本"""
        text = self.find_ele(
            AppiumBy.XPATH, f"//*[@class='android.widget.Toast']").text
        logger.info(f"获取到的文本是：{text}")
        return text

    def save_page_screenshot(self):
        """
        返回截图保存路径
        :return:
        """
        file_path = Utils.save_data("image")
        self.driver.save_screenshot(file_path)
        return file_path

    def save_page_source(self):
        """
        返回源码保存路径
        :return:
        """
        file_path = Utils.save_data("pagesource")
        with open(file_path, "w", encoding="utf8") as f:
            f.write(self.driver.page_source)
        return file_path
