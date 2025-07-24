"""
# -*- coding: utf-8 -*-
@File    : test_all_case.py
@Author  : admin1
@Date    : 2025/7/23 16:37
@Description : 
"""
from pathlib import Path

import allure
import pytest

from project_wechat_api_automatic_frame.commons.data_validate import verify_yaml
from project_wechat_api_automatic_frame.commons.extract_utils import ExtractUtil
from project_wechat_api_automatic_frame.commons.requests_utils import RequestUtil
from project_wechat_api_automatic_frame.commons.yaml_utils import read_testcase

# 工具类实例
ru = RequestUtil()
eu = ExtractUtil()


class TestAllCase:
    """动态生成测试用例"""
    pass


def assert_all_case(ret, assertion):
    """断言的执行"""
    assert_type, expected = assertion

    # 状态码断言
    if assert_type == "status_code":
        actual = ret.status_code
        assert actual == expected, f"状态码断言失败: 期望 {expected}, 实际 {actual}"

    # 文本内容断言
    elif assert_type == "text":
        actual = ret.text
        assert actual == expected, f"文本内容断言失败: 期望 {expected}, 实际 {actual}"

    # 包含断言
    elif assert_type == "contains":
        actual = ret.text
        assert expected in actual, f"文本不包含: {expected}"

    # JSON字段断言
    elif assert_type.startswith("$."):
        try:
            # 简化JSONPath实现
            data = ret.json()
            # 实际项目中应使用jsonpath库
            field = assert_type[2:]
            actual = data.get(field)
            assert actual == expected, f"JSON字段断言失败: {field} 期望 {expected}, 实际 {actual}"
        except Exception:
            pytest.fail("响应不是有效的JSON格式")

    else:
        pytest.fail(f"不支持的断言类型: {assert_type}")


def standard_case_flow(case_obj):
    # 替换需要使用提取值的参数 {{}}
    request_data = case_obj.request.__dict__  # 转换为字典
    new_request = eu.use_extracted_value(request_data)
    ret = ru.send_all_request(**new_request)  # 解包
    # 在响应中提取数据
    if case_obj.extract:
        for var_name, expr in case_obj.extract.items():
            eu.extract_value(ret, var_name, expr)
            # # 支持两种格式: 字符串或元组
            # if isinstance(expr, (list, tuple)) and len(expr) >= 2:
            #     # 格式: [expr, index]
            #     eu.extract_value(ret, var_name, expr[0], expr[1] if len(expr) > 1 else 0)
            # else:
            #     # 格式: expr
            #     eu.extract_value(ret, var_name, expr)
    # 断言
    # 4. 执行断言
    if case_obj.validate:
        for assertion in case_obj.validate:
            assert_all_case(ret, assertion)
    else:
        print("此用例无断言")


def create_test_case(yaml_path: Path):
    """创建test测试用例函数"""

    @pytest.mark.parametrize("caseinfo", read_testcase(yaml_path))
    def test_func(self, caseinfo):
        """动态生成的测试函数"""
        allure.dynamic.feature(caseinfo.feature or "未分类功能")
        allure.dynamic.story(caseinfo.story or "未分类场景")
        allure.dynamic.title(caseinfo.title)

        # 根据用例类型执行不同流程
        if caseinfo.flow_case:
            # 流程用例
            for step in caseinfo.steps:
                with allure.step(step.title):
                    standard_case_flow(step)
        else:
            # 单接口执行
            standard_case_flow(caseinfo)

        return test_func


# 循环获取所有yaml文件（一个yaml生成一个用例，然后把用例放到类下）
testcase_path = Path(__file__).parent  # Path获取当前文件的路径-->获取（父）testcase路径
# print(testcase_path)
yaml_case_list = testcase_path.glob("**/*.yaml")  # 获取当前目录下所有的yaml文件 “**”表示递归匹配所有子目录中的文件和文件夹
# print(yaml_case_list)
# 可以将结果转为列表后排序再进行函数生成
# yaml_case_list = list(testcase_path.glob("**/*.yaml"))
# yaml_case_list.sort()

for yaml_path in yaml_case_list:
    # print(yaml_path)  # 路径
    # print(yaml_path.stem)  # 文件名不带后缀
    # 通过反射把每次循环创建的函数加入到TestAllCase下面
    setattr(TestAllCase, "test_" + yaml_path.stem, create_test_case(yaml_path))  # （类名，函数名，函数）
