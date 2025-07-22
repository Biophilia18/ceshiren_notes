"""
# -*- coding: utf-8 -*-
@File    : ddt_util.py
@Author  : admin1
@Date    : 2025/7/22 16:42
@Description : 读取用例
"""
from pathlib import Path

import yaml


def read_test_case(yaml_path):
    """
    读取yaml测试用例文件
    :param yaml_path: 文件路径
    :return: 测试用例数据
    """
    with open(yaml_path,"r",encoding="utf-8") as f:
        return yaml.safe_load(f)
def get_all_test_cases():
    """
    获取所有测试用例文件
    :return: 测试用例文件路径表
    """
    test_case_dir = Path("testcases")
    return list(test_case_dir.glob("**/get_token.yaml"))