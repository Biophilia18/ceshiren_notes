"""
# -*- coding: utf-8 -*-
@File    : log_utli.py
@Author  : admin1
@Date    : 2025/7/24 18:11
@Description : 
"""
import logging
import os
import time
from logging.handlers import RotatingFileHandler

#
# # 日志配置
#
# # 创建logger实例
# logger = logging.getLogger('element_tracker')
# # 设置日志级别
# logger.setLevel(logging.DEBUG)
#
# # 流处理器
# ch = logging.StreamHandler()
# ch.setLevel(logging.DEBUG)
#
# # 日志打印格式
# formatter = logging.Formatter(
#     # '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
#     '[%(asctime)s] [%(levelname)s] [%(filename)s] [Line:%(lineno)d] [%(funcName)s] %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S'
# )
#
# # 添加格式配置
# ch.setFormatter(formatter)
# # 添加日志配置
# logger.addHandler(ch)
# 创建logger实例（保持不变）
logger = logging.getLogger('element_tracker')
logger.setLevel(logging.DEBUG)

# 创建日志目录
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)  # 确保目录存在

# 使用固定文件名 - 不再添加时间戳后缀
log_file = os.path.join(log_dir, "api_test.log")

# 创建轮转文件处理器 - 追加模式
file_handler = RotatingFileHandler(
    filename=log_file,
    maxBytes=10 * 1024 * 1024,  # 10MB
    backupCount=7,  # 保留7个备份
    encoding="utf-8",
    mode='a'  # 明确指定追加模式
)
file_handler.setLevel(logging.INFO)  # 文件记录INFO及以上级别

# 日志打印格式
formatter = logging.Formatter(
    '[%(asctime)s] [%(levelname)s] [%(filename)s] [Line:%(lineno)d] [%(funcName)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# 设置处理器格式
file_handler.setFormatter(formatter)

# 确保不添加重复的处理器
if not logger.handlers:
    # 添加处理器到logger
    logger.addHandler(file_handler)

    # 记录初始化信息（仅当第一次初始化时记录）
    logger.info("=" * 50)
    logger.info("日志系统已初始化")
    logger.info("日志文件: %s", os.path.abspath(log_file))
    logger.info("文件轮转: 最大10MB, 保留7个备份")
    logger.info("=" * 50)