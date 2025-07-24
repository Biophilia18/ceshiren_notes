"""
# -*- coding: utf-8 -*-
@File    : extract_utils.py
@Author  : admin1
@Date    : 2025/7/23 21:12
@Description : 
"""
import copy
import re

import jsonpath
import yaml
from requests import Response


class ExtractUtil:
    """变量提取与替换工具"""

    @staticmethod
    def write_yaml(data: dict):
        """写人提取到的变量"""
        with open("extract.yaml", "w", encoding="utf-8") as f:
            yaml.safe_dump(data, f, allow_unicode=True)

    @staticmethod
    def read_yaml() -> dict:
        """读取extract.yaml里的变量"""
        try:
            with open("extract.yaml", "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except FileNotFoundError:
            return {}

    def extract_value(self, res: Response, var_name: str, expr: str, index: int = 0):
        """
        从响应里提取变量并保存
        :param res: 响应对象
        :param var_name: 变量名称
        :param expr: 提取表达式
        :param index: 匹配结果的索引位置
        :return:
        """
        # 深拷贝一份响应
        new_res = copy.deepcopy(res)

        # 确保有json属性
        try:
            if not hasattr(new_res, 'json') or callable(new_res.json()):
                new_res.json = new_res.json()
        except Exception:
            new_res.json = {"error": "Response is not JSON format"}
        # 根据表达式提取数据
        if expr.startswith("$"):  # jsonpath提取
            data = new_res.json
            lst = jsonpath.jsonpath(data, expr)
        else:  # 正则表达式
            text = getattr(new_res, 'text', '') or getattr(new_res, 'content', b'').decode('utf-8', 'ignore')
            lst = re.findall(expr, text)
        # 保存提取的变量
        if lst and len(lst) > index:
            self.write_yaml({var_name: lst[index]})

    def use_extracted_value(self, data: any):
        """
        替换数据中的变量引用 {{var_name}}
        支持的数据：字符串、列表、字典
        :param data:
        :return:
        """
        if isinstance(data, str):
            return self._replace_in_string(data)
        elif isinstance(data, list):
            return [self.use_extracted_value(item) for item in data]
        elif isinstance(data, dict):
            return {k: self.use_extracted_value(v) for k, v in data.items()}
        return data

    def _replace_in_string(self, value: str) -> str:
        """替换字符串中的变量引用"""
        variables = self.read_yaml()
        # 匹配格式
        pattern = r'\{\{\s*(\w+)\s*\}\}'

        # 替换函数
        def replace_match(match):
            var_name = match.group(1)
            return str(variables.get(var_name, match.group(0)))

        return re.sub(pattern, replace_match, value)
