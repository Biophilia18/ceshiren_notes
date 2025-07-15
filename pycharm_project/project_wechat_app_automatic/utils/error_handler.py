"""
# -*- coding: utf-8 -*-
@File    : error_handler.py
@Author  : admin1
@Date    : 2025/7/15 14:02
@Description : 
"""
import allure
from appium.webdriver.common.appiumby import AppiumBy

from project_wechat_app_automatic.utils.log_util import logger

# 弹窗黑名单
popup_handles = [
    (AppiumBy.XPATH, "//*[@text='确定']"),
    (AppiumBy.XPATH, "//*[@text='取消']")
]


def handle_popup(func):
    """
    装饰器：自动处理应用弹窗
    功能：
    1. 在元素查找失败时尝试关闭弹窗
    2. 提供重试机制
    3. 记录错误截图和页面源码
    """

    def run(*args, **kwargs):
        baseapge = args[0]
        try:
            logger.info(f"开始查找元素：{args[2]}")
            ret = func(*args, **kwargs)
            return ret
        except Exception as e:
            logger.info(f"未找到元素{args[2]},处理异常")
            image_path = baseapge.save_page_screenshot()
            allure.attach.file(
                image_path,
                name="查找元素异常截图",
                attachment_type=allure.attachment_type.PNG
            )
            pagesource_path = baseapge.save_page_source()
            allure.attach.file(
                pagesource_path,
                name="查找元素异常页面源码",
                attachment_type=allure.attachment_type.TEXT
            )
        # 遍历黑名单列表
        for p in popup_handles:
            baseapge.set_implicitly_wait()
            eles = baseapge.driver.find_elements(*p)
            if len(eles) > 0:
                baseapge.driver.find_elements(*p)[0].click()
                baseapge.set_implicitly_wait(15)
                return func(*args, **kwargs)
        logger.error(f"遍历黑名单，仍未找到元素，异常信息为：{e}")
        raise e

    return run
