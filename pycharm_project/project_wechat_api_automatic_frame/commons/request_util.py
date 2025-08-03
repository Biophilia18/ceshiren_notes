"""
# -*- coding: utf-8 -*-
@File    : request_util.py
@Author  : admin1
@Date    : 2025/7/24 17:56
@Description : 封装请求工具类
"""
import requests


class RequestUtil:
    def __init__(self):
        self.sess = requests.session()  # 同一个session方便管理cookie

    def send_all_request(self, **kwargs):
        """发送请求，返回响应"""
        # 处理参数
        # for key, value in kwargs.items():
        #     if key == "params" and "access_token" in kwargs['params']:
        # 检查必要参数
        required_fields = ['url', 'method']
        missing = [field for field in required_fields if field not in kwargs]
        if missing:
            raise ValueError(f"缺少必要请求参数: {', '.join(missing)}")
            # 添加默认超时设置（防止永久等待）
        if 'timeout' not in kwargs:
            kwargs['timeout'] = 10  # 默认10秒超时

        return self.sess.request(**kwargs)
