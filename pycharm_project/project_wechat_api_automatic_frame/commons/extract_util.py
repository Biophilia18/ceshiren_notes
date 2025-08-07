"""
# -*- coding: utf-8 -*-
@File    : extract_util.py
@Author  : admin1
@Date    : 2025/7/24 19:30
@Description : 解析提取变量
"""
import copy
import re

import jsonpath
import yaml
from requests import Response

from project_wechat_api_automatic_frame.commons.data_process_util import DataProcee
from project_wechat_api_automatic_frame.commons.log_utli import logger
from project_wechat_api_automatic_frame.commons.yaml_util import write_yaml


class ExtractUtil:
    def extract_value(self, res: Response, var_name, attr_name, expr: str, index=0):
        # 深拷贝一份响应，避免对修改影响原响应
        new_res = copy.deepcopy(res)
        # 将响应的json方法改成属性
        try:
            new_res.json = new_res.json()
        except Exception:
            new_res.json = {"msg": "response is not belong to json type"}
        # 通过反射获取对应属性值
        data = getattr(new_res, attr_name)
        # 判断提取方式
        try:
            if expr.startswith("$"):
                lst = jsonpath.jsonpath(dict(data), expr)
            else:
                lst = re.findall(expr, str(data))
            if lst:  # 写入extract.yaml
                write_yaml({var_name: lst[index]})
                logger.info(f"【变量提取】{var_name} = {lst[index]} (来源: {attr_name}, 表达式: {expr})")
        except Exception:
            ValueError(f"提取表达式有误：{expr}")

    def use_extract_value(self, data: dict):
        """替换形如 ${fun()} 的表达式为具体的值"""
        #将字典转为str
        data_str = yaml.safe_dump(data)
        # regexp = "\\$\\{(.*? )\\}"            # ${token}
        # regexp = "\\$\\{(.*? )\\((.*?)\\)\\}"   # ${函数名(参数)}  \\( == (
        regexp = "\\$\\{(\\w+)\\((.*?)\\)\\}"
        # \\w+ 表示“匹配一个或多个字母、数字或下划线”，这是一个更明确的方式来匹配函数
        # 限定了函数名的格式，只允许字母、数字和下划线，避免了错误匹配
        matches = re.findall(regexp,data_str)
        for match in matches:
            # print(f"需要替换的内容：{match}")
            if match[1] == "": # 没有参数
                # print("替换的内容原值：", match[0])
                new_val = getattr(DataProcee(), match[0])()
            else: # 1-N个参数
                # print(f"替换信息：match[0]:{match[0]} match[1]:{match[1]} 取match1:{match[1].split(',')}")
                f_name = match[0]
                args = match[1].split(',')
                # new_val = getattr(DataProcee(), match[0])(*(match[1].split(",")))
                new_val = getattr(DataProcee(), f_name)(*args)
            if isinstance(new_val, str) and new_val.isdigit():
                # new_val = f"'{new_val}'" # 保证原来的字符串型数字情况
                new_val = "'" + new_val + "'"
            if isinstance(new_val, int):
                new_val = f"'{new_val}'"
            old_val = "${" + match[0] + "(" + match[1] + ")}"

            # 把旧的值替换成函数返回后的新的值
            data_str = data_str.replace(old_val, new_val)
            # print(f"new val:{new_val}, old val:{old_val}, 请求时的值:{data_str}")
        return yaml.safe_load(data_str)

    def use_extract_value_ddt(self, data: dict, data_row: dict = None):
        """替换形如 ${fun()} 或 ${data.xxx} 的表达式"""
        # 将字典转为字符串处理
        data_str = yaml.safe_dump(data)

        # 替换数据驱动变量 ${data.xxx}
        if data_row:
            for key, value in data_row.items():
                placeholder = f"${{data.{key}}}"
                # 处理列表类型（如 department 字段）
                if isinstance(value, list):
                    value_str = str(value).replace("'", '"')  # 转换为 JSON 数组格式
                    data_str = data_str.replace(placeholder, value_str)
                else:
                    data_str = data_str.replace(placeholder, str(value))

        # 替换函数调用 ${func()}
        regexp = "\\$\\{(\\w+)\\((.*?)\\)\\}"
        matches = re.findall(regexp, data_str)

        for match in matches:
            func_name = match[0]
            func_args = match[1]

            # 调用对应的方法获取值
            if func_args == "":
                new_val = getattr(DataProcee(), func_name)()
            else:
                args_list = [arg.strip() for arg in func_args.split(',')]
                new_val = getattr(DataProcee(), func_name)(*args_list)

            # 类型处理
            if isinstance(new_val, int):
                new_val = f"'{str(new_val)}'"
            elif not isinstance(new_val, str):
                new_val = str(new_val)
            elif new_val.isdigit():
                new_val = f"'{new_val}'"

            old_val = "${" + func_name + "(" + func_args + ")}"
            data_str = data_str.replace(old_val, new_val)

        return yaml.safe_load(data_str)