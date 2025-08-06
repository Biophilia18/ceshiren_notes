"""
# -*- coding: utf-8 -*-
@File    : main.py
@Author  : admin1
@Date    : 2025/7/23 11:46
@Description : 
"""
import codecs
import os
import sys
import time

import pytest

if __name__ == '__main__':

    pytest.main()
    # 生成allure 报告
    time.sleep(3)
    os.system("allure generate ./temps -o ./reports --clean")
    # os.system("allure open ./reports")
