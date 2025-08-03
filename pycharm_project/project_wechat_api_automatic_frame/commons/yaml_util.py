"""
# -*- coding: utf-8 -*-
@File    : yaml_util.py
@Author  : admin1
@Date    : 2025/7/24 16:58
@Description : 
"""
import yaml


def read_yaml_by_key(key):
    with open("extract.yaml", "r", encoding="utf-8") as f:  # 路径以main.py文件为起始点
        return yaml.safe_load(f)[key]


def read_yaml_all():
    with open("extract.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def read_testcase(yaml_path):
    with open(yaml_path, encoding="utf-8") as f:
        val = yaml.safe_load(f)
        if val is None:
            raise ValueError(f"yaml文件为空或内容无效：{yaml_path}")
        return val


def write_yaml(data: dict):
    with open("extract.yaml", "a", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True)


if __name__ == '__main__':
    print(read_testcase("../testcases/get_access_token.yaml"))
