"""
# -*- coding: utf-8 -*-
@File    : utils.py
@Author  : admin1
@Date    : 2025/7/15 10:52
@Description : 
"""
import os.path
import time

import yaml

from project_wechat_app_automatic.conftest import root_path
from project_wechat_app_automatic.utils.log_util import logger


class Utils:
    @classmethod
    def get_file_abs_path(cls, path_name):
        """
        os.path.join跨平台兼容拼接路径
        :param path_name:
        :return:
        """
        return os.path.join(root_path, path_name)

    @classmethod
    def get_current_time(cls):
        """获取当前时间"""
        return time.strftime("%Y-%m-%d-%H-%M-%S")

    @classmethod
    def save_data(cls, source_type: str):
        """
        保存文件
        :param source_type:文件类型：image为图片，pagesource为页面源码
        :return: 返回文件保存的路径
        """
        # 资源类型映射
        source_config = {
            "image": {
                "extension": ".png",
                "directory": "images"
            },
            "pagesource": {
                "extension": ".xml",
                "directory": "page_source"
            }
        }
        if source_type not in source_config:
            logger.warning(f"不支持的资源类型：{source_type}")
            return None
        config = source_config[source_type]
        file_name = f"{cls.get_current_time()}{config['extension']}"
        target_dir = os.path.join(root_path, config['directory'])
        os.makedirs(target_dir, exist_ok=True)  # 如果不存在则创建

        file_path = os.path.join(target_dir, file_name)
        logger.warning(f"资源保存路径：{file_path}")
        return file_path
def load_test_data(filename):
    try:
        with open(filename,'r',encoding='utf-8') as f:
            test_data = yaml.safe_load(f)
            logger.info(f"从{filename}中加载{len(test_data)}条数据。")
            return test_data
    except FileExistsError as e:
        logger.warning(f"文件不存在，{str(e)}")