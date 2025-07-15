"""
# -*- coding: utf-8 -*-
@File    : conftest.py
@Author  : admin1
@Date    : 2025/7/15 10:35
@Description : 
"""
import os
import sys

from project_wechat_app_automatic.utils.log_util import logger

# 添加前项目路径到环境变量
root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logger.info(f"当前项目路径为 {root_path}")
sys.path.append(root_path)