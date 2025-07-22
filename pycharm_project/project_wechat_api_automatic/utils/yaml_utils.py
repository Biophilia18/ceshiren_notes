"""
# -*- coding: utf-8 -*-
@File    : yaml_utils.py
@Author  : admin1
@Date    : 2025/7/21 12:55
@Description : 
"""
import yaml


def write_yaml(data):
    """
    写入变量到yaml文件
    :param data: 需要写入的数据
    :return:
    """
    with open("extract.yaml", "w", encoding='utf-8') as f:
        yaml.safe_dump(data, f)


def read_yaml(key):
    """
    根据key值返回读取到的yaml值
    :param key:
    :return:
    """
    try:
        with open("extract.yaml", "r", encoding='utf-8') as f:
            data = yaml.safe_load(f) or {}
            return data.get(key)
    except FileNotFoundError:
        return None


def read_all():
    try:
        with open("extract.yaml", "r", encoding='utf-8') as f:
            data = yaml.safe_load(f) or {}
            return data
    except FileNotFoundError:
        return None


def clean_yaml():
    """
    情况yaml文件
    :return:
    """
    with open("extract.yaml", "w", encoding="utf-8") as f:
        f.write("")


if __name__ == '__main__':
    data = {"token": "123123"}
    write_yaml(data)
    print(f"写入后的内容：{read_yaml('token')}")
    clean_yaml()
    print(f"清空后的内容：{read_yaml('token')}")
