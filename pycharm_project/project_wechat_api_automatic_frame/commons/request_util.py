"""
# -*- coding: utf-8 -*-
@File    : request_util.py
@Author  : admin1
@Date    : 2025/7/24 17:56
@Description : 封装请求工具类
"""
import requests

from project_wechat_api_automatic_frame.commons.log_utli import logger


class RequestUtil:
    def __init__(self):
        self.sess = requests.session()  # 同一个session方便管理cookie

    def send_all_request(self, **kwargs):
        """发送请求，返回响应"""
        # 处理参数
        # for key, value in kwargs.items():
        #     if key == "params" and "access_token" in kwargs['params']:
        logger.info(f"【请求发送】Method: {kwargs.get('method')}, URL: {kwargs.get('url')}")
        # logger.debug(f"请求参数: {kwargs}")  # 详细参数用debug级别
        # 检查必要参数
        required_fields = ['url', 'method']
        missing = [field for field in required_fields if field not in kwargs]
        if missing:
            raise ValueError(f"缺少必要请求参数: {', '.join(missing)}")
            # 添加默认超时设置（防止永久等待）
        if 'timeout' not in kwargs:
            kwargs['timeout'] = 10  # 默认10秒超时
        # 记录参数
        for key, val in kwargs.items():
            logger.info(f"请求{key} 参数：{val}")
        res = self.sess.request(**kwargs)
        logger.info(f"【响应接收】状态码: {res.status_code}, 耗时: {res.elapsed.total_seconds()}s")
        logger.debug(f"响应内容: {res.text}")  # 详细响应用debug级别
        return res
