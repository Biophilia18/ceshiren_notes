"""
# -*- coding: utf-8 -*-
@File    : test_all_case.py
@Author  : admin1
@Date    : 2025/7/22 16:48
@Description : 动态测试生成器
"""
from project_wechat_api_automatic.utils.ddt_util import read_test_case, get_all_test_cases
from project_wechat_api_automatic.utils.extract_utils import extract_value, save_extract
from project_wechat_api_automatic.utils.request_utils import RequestUtil


class TestAllCases:
    pass


def create_test_case_function(yaml_path):
    """
    根据yaml文件动态生成测试用例
    :param yaml_path:文件路径
    :return: 测试方法
    """
    def test_func(self):
        # 1.读取测试用例
        test_case = read_test_case(yaml_path)
        print(f"\n========执行用例：{test_case['name']}========")
        print(f"描述：{test_case.get('description', '')}")
        # 2.发送请求
        ru = RequestUtil()
        response = ru.send_request(**test_case["request"])
        # 3.变量提取
        if "extract" in test_case:
            extract_results = {}
            for var_name, expr in test_case['extract'].items():
                value = extract_value(response, expr)
                if value is not None:
                    # 保存到extract.yaml
                    save_extract(var_name, value)
                    extract_results[var_name] = value
                    print(f"提取变量：{var_name} = {value}")
                else:
                    print(f"变量提取失败：{var_name} ({expr})")
        # 4.断言验证
        if "validate" in test_case:
            for assertion in test_case["validate"]:
                # 解析断言配置
                asse_type = assertion['type']
                expected = assertion['expected']
                actual_val = assertion['actual']

                if actual_val == "status_code":
                    actual = response.status_code
                elif actual_val.startwith("$."):
                    actual = extract_value(response, actual_val)
                else:
                    try:
                        actual = response.json().get(actual_val)
                    except:
                        actual = response.text
                # 执行断言
                if asse_type == 'eq':
                    assert actual == expected, f"断言失败：actual=>{actual} != expected=>{expected}"
                    print(f"断言成功：actual=>{actual} == expected=>{expected}")

    return test_func


# 获取所有测试用例文件
test_case_files = get_all_test_cases()

# 动态创建测试方法
for file_path in test_case_files:
    test_name = f"test_{file_path.stem}"
    # 创建测试方法
    test_func = create_test_case_function(file_path)
    # 添加到测试类
    setattr(TestAllCases, test_name, test_func)
