"""
# -*- coding: utf-8 -*-
@File    : main.py
@Author  : admin1
@Date    : 2025/6/6 14:04
@Description : 
"""
import os
import time

import pytest

if __name__ == '__main__':
    pytest.main(['-vs --alluredir=./temps --clean-alluredir'])
    time.sleep(3)
    os.system("allure generate ./temps -o ./report --clean")
    os.system("allure open ./report")
