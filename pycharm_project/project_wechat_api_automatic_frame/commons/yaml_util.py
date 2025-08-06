"""
# -*- coding: utf-8 -*-
@File    : yaml_util.py
@Author  : admin1
@Date    : 2025/7/24 16:58
@Description : 
"""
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


def write_yaml(data: dict):
    with open("extract.yaml", "a", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True)


if __name__ == '__main__':
    print(read_testcase("../testcases/get_access_token.yaml"))
