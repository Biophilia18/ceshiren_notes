"""
# -*- coding: utf-8 -*-
@File    : test_all_case.py
@Author  : admin1
@Date    : 2025/7/24 18:39
@Description : 
"""
import traceback
from pathlib import Path

import allure
import pytest

from project_wechat_api_automatic_frame.commons.assert_util import AssertUtil
from project_wechat_api_automatic_frame.commons.case_validate_util import verify_yaml
from project_wechat_api_automatic_frame.commons.extract_util import ExtractUtil
from project_wechat_api_automatic_frame.commons.log_utli import logger
from project_wechat_api_automatic_frame.commons.request_util import RequestUtil
from project_wechat_api_automatic_frame.commons.yaml_util import read_testcase

ru = RequestUtil()
eu = ExtractUtil()
au = AssertUtil()


@allure.epic("项目：wechat api test on Contact Management")
class TestAllCase:
    pass


def standard_case_flow(case_obj):
    """一个用例标准流程"""

    # print(case_obj)
    logger.info(f"【用例开始】{case_obj.feature} -> {case_obj.story} -> {case_obj.title}")
    # 使用需要替换的值，发送请求
    res = ru.send_all_request(**eu.use_extract_value(case_obj.request))
    # 请求后从响应里提取变量
    if case_obj.extract:
        # 格式   access_token: [json,'$.access_token',0]
        for key, value in case_obj.extract.items():
            eu.extract_value(res, key, *value)
    try:
        if case_obj.validate:
            for assert_type, value in eu.use_extract_value(case_obj.validate).items():
                au.assert_all_case(res, assert_type, value)
        else:
            print(f"此用例没有断言")
    except Exception as e:
        logger.error(f"断言失败：{str(traceback.format_exc())}")

def create_test_case(yamp_path):
    """根据指定的yamlpath生成测试用例函数并返回"""

    @pytest.mark.parametrize("caseinfo", read_testcase(yamp_path))
    def func(self, caseinfo):
        # 校验yaml用例信息
        global case_obj
        if isinstance(caseinfo,list): # 流程用例
            # print(f"判断caseinfo是list:{type(caseinfo)}")
            logger.info(f"YAML路径：{yamp_path}")
            for case in caseinfo:
                case_obj = verify_yaml(case)
                standard_case_flow(case_obj)
        else: # 单接口
            # print(f"判断caseinfo bu是list:{type(caseinfo)}")
            logger.info(f"YAML路径：{yamp_path}")
            case_obj = verify_yaml(caseinfo)
            standard_case_flow(case_obj)
        # 定制allure报告
        # print(f"定制allure{case_obj.feature} | {case_obj.story} | {case_obj.title}")
        allure.dynamic.feature(case_obj.feature)
        allure.dynamic.story(case_obj.story)
        allure.dynamic.title(case_obj.title)
        # 用例的标准化流程


    return func


# 循环获取所有yaml文件，一个文件生成一个测试用例，然后动态添加到测试类
testcases_path = Path(__file__).parent
yaml_case_list = testcases_path.glob("**/*.yaml")
for yamp_path in yaml_case_list:
    setattr(TestAllCase, "test_" + yamp_path.stem, create_test_case(yamp_path))
#     # stem方法获取除后缀的文件名
# for y in yaml_case_list:
#     print(y,y.stem)
