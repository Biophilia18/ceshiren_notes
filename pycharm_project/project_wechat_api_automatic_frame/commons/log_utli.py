"""
# -*- coding: utf-8 -*-
@File    : log_utli.py
@Author  : admin1
@Date    : 2025/7/24 18:11
@Description : 
"""
import logging

# 日志配置

# 创建logger实例
logger = logging.getLogger('element_tracker')
# 设置日志级别
logger.setLevel(logging.DEBUG)

# 流处理器
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

# 日志打印格式
formatter = logging.Formatter(
    # '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    '[%(asctime)s] [%(levelname)s] [%(filename)s] [Line:%(lineno)d] [%(funcName)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 添加格式配置
ch.setFormatter(formatter)
# 添加日志配置
logger.addHandler(ch)