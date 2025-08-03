"""
# -*- coding: utf-8 -*-
@File    : data_process_util.py
@Author  : admin1
@Date    : 2025/7/24 20:22
@Description : 
"""
from pathlib import Path

import yaml


class DataProcee:
    def read_yaml(self, key):
        with open("extract.yaml", encoding="utf-8") as f:
            val = yaml.safe_load(f)
            # print(f"读取ext: {val}")
        return val[key]

