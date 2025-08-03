"""
# -*- coding: utf-8 -*-
@File    : conftest.py
@Author  : admin1
@Date    : 2025/7/23 12:05
@Description : 
"""
import pytest


@pytest.fixture(scope="session", autouse=True)
def clean_extract_yaml():
    """每个测试用例执行前清空变量"""
    with open("extract.yaml", "w") as f:
        f.write("")
