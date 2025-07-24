"""
# -*- coding: utf-8 -*-
@File    : yaml_utils.py
@Author  : admin1
@Date    : 2025/7/23 16:48
@Description : 
"""
from pathlib import Path

import yaml

from project_wechat_api_automatic_frame.commons.data_validate import verify_yaml


def read_testcase(yaml_path:Path)-> list:
    """读取yaml测试用例文件，返回testcase对象列表"""
    with open(yaml_path, "r", encoding="utf-8") as f:
        raw_data = yaml.safe_load(f)
    cases = []
    if isinstance(raw_data, dict):
        cases.append(verify_yaml(raw_data))
    elif isinstance(raw_data,list):
        for item in raw_data:
            if isinstance(item,dict):
                cases.append(verify_yaml(item))
    else:
        raise ValueError(f"无效的yaml格式：{yaml_path}")

    return cases
