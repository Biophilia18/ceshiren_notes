"""
# -*- coding: utf-8 -*-
@File    : request_utils.py
@Author  : admin1
@Date    : 2025/7/21 12:55
@Description :  request请求类封装，统一HTTP请求封装
"""
import requests

from project_wechat_api_automatic.utils.extract_utils import read_extract


class RequestUtil:
    """
    请求工具类，封装所有接口请求操作
    """
    # 初始化创建一个session对象 保持会话，自动管理cookie
    session = requests.session()

    @classmethod
    def send_request(cls, **kwargs):
        """
        发送请求并自动处理token
        :param kwargs: 请求参数
        :return: 响应对象
        """
        # 1.读取本地extract中的token
        access_token = read_extract("access_token")
        # 2.检查token是否存在
        if not access_token:
            raise ValueError("access_token不存在，请先获取再执行！")
        # 3.添加token到请求参数
        params = kwargs.get("params",{})
        params["access_token"] = access_token
        kwargs["params"] = params
        # 4.发送请求
        try:
            response = cls.session.request(**kwargs)
            # 打印请求信息便于调试
            print(f"\n请求：{kwargs.get('method')}{kwargs.get('url')}")
            print(f"参数：{kwargs.get('params')}")
            if "json" in params:
                print(f"请求体：{kwargs['json']}")
            print(f"响应状态：{response.status_code}")
            print(f"响应内容：{response.text[:100]}")
            return response
        except Exception as e:
            print(f"请求发送失败：{str(e)}")
            raise


