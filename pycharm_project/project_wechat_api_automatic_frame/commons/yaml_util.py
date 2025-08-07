"""
# -*- coding: utf-8 -*-
@File    : yaml_util.py
@Author  : admin1
@Date    : 2025/7/24 16:58
@Description : 
"""
import csv
import json
from pathlib import Path

import yaml


def read_yaml_by_key(key):
    with open("extract.yaml", "r", encoding="utf-8") as f:  # 路径以main.py文件为起始点
        return yaml.safe_load(f)[key]


def read_yaml_all():
    with open("extract.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# def read_testcase(yaml_path):
#     with open(yaml_path, encoding="utf-8") as f:
#         val = yaml.safe_load(f)
#         if val is None:
#             raise ValueError(f"yaml文件为空或内容无效：{yaml_path}")
#         return val
def read_testcase(yaml_path):
    with open(yaml_path, encoding="utf-8") as f:
        case_list = yaml.safe_load(f)  # 值是字典元素的list
        if case_list is None:
            raise ValueError(f"yaml文件为空或内容无效：{yaml_path}")
        elif len(case_list) >= 2:
            print("流程用例 [{}, {}, {}] 改成  [[{}, {}, {}]]")  # parametrize解包一层
            return [case_list]
        else:
            # print("单接口或者DDT数据驱动用例 [{}]")
            if "parametrize" in dict(*case_list).keys():
                print("数据驱动用例。  [{正例}, {反例}, {反例}]")
                return case_list
            else:
                print("单接口用例")
                return case_list


def load_external_data(file_path, file_fmt):
    # if not file_path.exists():
    #     raise FileExistsError(f"数据文件不存在：{file_path}")
    if file_fmt == "csv":
        with open(file_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    elif format == 'json':
        with open(file_path, encoding='utf-8') as f:
            return json.load(f)
    elif format == 'yaml':
        with open(file_path, encoding='utf-8') as f:
            return yaml.safe_load(f)
    else:
        raise ValueError(f"不支持的数据格式: {format}")


def read_testcase_ddt(yaml_path):
    with open(yaml_path, encoding="utf-8") as f:
        case_list = yaml.safe_load(f)
        if case_list is None:
            raise ValueError(f"yaml文件为空或内容无效：{yaml_path}")

        # 处理每个用例的数据驱动
        processed_cases = []
        for case in case_list:
            if 'data_source' in case:
                data_source = case['data_source']
                file_path = data_source.get('file')
                file_fmt = data_source.get('format', 'csv')
                # 构建绝对路径
                yaml_dir = Path(yaml_path).parent
                abs_file_path = yaml_dir / file_path
                # 加载外部数据
                test_data = load_external_data(r"E:\FileMgr\ceshiren\pycharm_project\project_wechat_api_automatic_frame\testcases\testdata\member.csv", file_fmt)
                # 为每条数据生成一个独立的用例字典
                for data_row in test_data:
                    new_case = case.copy()
                    # 存储数据行（稍后用于变量替换）
                    new_case['__data_row__'] = data_row
                    # 添加数据标识到标题
                    if 'title' in new_case:
                        data_id = data_row.get('id') or data_row.get('userid') or ""
                        new_case['title'] = f"{new_case['title']} [数据:{data_id}]"
                    processed_cases.append(new_case)
            else:
                processed_cases.append(case)
        return processed_cases


def write_yaml(data: dict):
    with open("extract.yaml", "a", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True)


if __name__ == '__main__':
    print(read_testcase("../testcases/get_access_token.yaml"))
