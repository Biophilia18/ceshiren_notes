"""
# -*- coding: utf-8 -*-
@File    : conftest.py
@Author  : admin1
@Date    : 2025/7/21 14:02
@Description : 
"""
import os.path

import pytest

from project_wechat_api_automatic.utils.yaml_utils import clean_yaml


@pytest.fixture(scope='session', autouse=True)
def global_setup():
    """全局初始化"""
    print("\n======================测试开始======================")
    # 确保extract.yaml文件存在
    if not os.path.exists("extract.yaml"):
        open("extract.yaml","w").close()
    # 情况extract.yaml文件内容
    clean_yaml()
    yield
    print("\n======================测试结束======================")
