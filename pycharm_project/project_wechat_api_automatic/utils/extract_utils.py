"""
# -*- coding: utf-8 -*-
@File    : extract_utils.py
@Author  : admin1
@Date    : 2025/7/21 12:55
@Description : 中间变量的提取保存与替换
"""
import os.path
import re
import yaml
from jsonpath_ng import parse

from project_wechat_api_automatic.utils.yaml_utils import read_all

EXTRACT_FILE = "../extract.yaml"


def save_extract(key, value):
    """
    保存变量到extract.yaml文件
    :param key: 变量名
    :param value: 变量值
    :return:
    """
    # 1.读取现有数据
    data = {}
    if os.path.exists(EXTRACT_FILE):
        # data = read_all()
        with open(EXTRACT_FILE, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f) or {}
    # 2.更新数据
    data[key] = value
    # 3.写入数据
    with open(EXTRACT_FILE, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f)


def read_extract(key, default=None):
    """
    读取extract.yaml文件变量值
    :param key: 变量名
    :param default: 变量值，默认为None
    :return:
    """
    if not os.path.exists(EXTRACT_FILE):
        return default
    with open(EXTRACT_FILE, "r", encoding='utf-8') as f:
        data = yaml.safe_load(f)
        return data.get(key, default)
    # dict.get()


def extract_value(response, expr):
    """
    从响应中提取值
    :param response: requests响应对象
    :param expr: 提取表达式（jsonpath或者正则表达式）
    :return:
    """
    # 处理表达式
    if expr.startwith("$."):
        try:
            # 解析jsonpath表达式
            jsonpath_expr = parse(expr)
            # 查找匹配的值
            matches = [match.value for match in jsonpath_expr.find(response.json())]
            return matches[0] if matches else None
        except Exception as e:
            print(f'jsonpath提取失败：{str(e)}')
            return None
    else:
        try:
            matches = re.findall(expr, response.text)
            return matches[0] if matches else None
        except Exception as e:
            print(f"正则提取失败：{str(e)}")
            return None
