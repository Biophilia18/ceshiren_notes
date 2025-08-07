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
import yaml

from project_wechat_api_automatic_frame.commons.assert_util import AssertUtil
from project_wechat_api_automatic_frame.commons.case_validate_util import verify_yaml
from project_wechat_api_automatic_frame.commons.extract_util import ExtractUtil
from project_wechat_api_automatic_frame.commons.log_utli import logger
from project_wechat_api_automatic_frame.commons.request_util import RequestUtil
from project_wechat_api_automatic_frame.commons.yaml_util import read_testcase, read_testcase_ddt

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
    # 使用allure.step添加步骤详情
    with allure.step("准备请求数据"):
        allure.attach(
            name="请求参数",
            body=yaml.dump(case_obj.request),
            attachment_type=allure.attachment_type.YAML
        )
    try:
        processed_request = eu.use_extract_value(case_obj.request)
        logger.info(f"处理后的请求参数：{processed_request}")
        with allure.step("发送请求"):
            # 使用需要替换的值，发送请求
            res = ru.send_all_request(**processed_request)
            # 记录响应
            allure.attach(
                name="响应内容",
                body=res.text,
                attachment_type=allure.attachment_type.TEXT
            )

        # 请求后从响应里提取变量
        if case_obj.extract:
            with allure.step("提取变量"):
                # 格式   access_token: [json,'$.access_token',0]
                for key, value in case_obj.extract.items():
                    eu.extract_value(res, key, *value)
                    allure.attach(
                        name=f"提取变量: {key}",
                        body=str(value),
                        attachment_type=allure.attachment_type.TEXT
                    )
        if case_obj.validate:
            with allure.step("执行断言"):
                for assert_type, value in eu.use_extract_value(case_obj.validate).items():
                    au.assert_all_case(res, assert_type, value)
        else:
            print(f"此用例没有断言")
    except Exception as e:
        logger.error(f"用例执行失败：{str(e)}")
        # 记录详细错误
        allure.attach(
            name="错误堆栈",
            body=traceback.format_exc(),
            attachment_type=allure.attachment_type.TEXT
        )
        raise

def create_test_case(yamp_path):
    """根据指定的yamlpath生成测试用例函数并返回"""

    @pytest.mark.parametrize("caseinfo", read_testcase(yamp_path))
    def func(self, caseinfo):
        # 校验yaml用例信息
        global case_obj
        if isinstance(caseinfo,list): # 流程用例
            # print(f"判断caseinfo是list:{type(caseinfo)}")
            logger.info(f"流程用例 - YAML路径：{yamp_path}")
            first_case = verify_yaml(caseinfo[0])
            allure.dynamic.feature(first_case.feature)
            allure.dynamic.story(first_case.story)
            allure.dynamic.title(f"{first_case.title} (全流程)")
            for i, case in enumerate(caseinfo):
                step_title = f"步骤 {i+1} :{case.get('title','未命名步骤')}"
                with allure.step(step_title):
                    case_obj = verify_yaml(case)
                    standard_case_flow(case_obj)
        else: # 单接口
            # print(f"判断caseinfo bu是list:{type(caseinfo)}")
            logger.info(f"单接口用例 - YAML路径：{yamp_path}")
            case_obj = verify_yaml(caseinfo)
            allure.dynamic.feature(case_obj.feature)
            allure.dynamic.story(case_obj.story)
            allure.dynamic.title(case_obj.title)

            standard_case_flow(case_obj)

        # 定制allure报告
        # print(f"定制allure{case_obj.feature} | {case_obj.story} | {case_obj.title}")

        # 用例的标准化流程

    return func


def standard_case_flow_ddt(case_obj):
    """一个用例标准流程（支持数据驱动）"""
    # 检查是否有数据行（数据驱动）
    data_row = getattr(case_obj, '__data_row__', None)

    # 添加数据标识到日志标题
    title = case_obj.title
    if data_row:
        data_id = data_row.get('id') or data_row.get('userid') or ""
        title = f"{title} [数据:{data_id}]"

    logger.info(f"【用例开始】{case_obj.feature} -> {case_obj.story} -> {title}")

    # 使用需要替换的值，发送请求
    try:
        # 传入数据行进行变量替换
        request_data = eu.use_extract_value_ddt(case_obj.request, data_row)
        res = ru.send_all_request(**request_data)

        # 请求后从响应里提取变量
        if case_obj.extract:
            for key, value in case_obj.extract.items():
                eu.extract_value(res, key, *value)

        # 执行断言
        if case_obj.validate:
            # 使用数据行替换验证数据中的变量
            validate_data = eu.use_extract_value_ddt(case_obj.validate, data_row)
            for assert_type, value in validate_data.items():
                au.assert_all_case(res, assert_type, value)
        else:
            logger.info("此用例没有断言")
    except Exception as e:
        logger.error(f"用例执行失败: {str(e)}")
        raise


def create_test_case_ddt(yamp_path):
    """根据指定的yamlpath生成测试用例函数并返回"""

    @pytest.mark.parametrize("caseinfo", read_testcase_ddt(yamp_path))
    def func(self, caseinfo):
        # 校验yaml用例信息
        case_obj = verify_yaml(caseinfo)

        # 定制allure报告
        allure.dynamic.feature(case_obj.feature)
        allure.dynamic.story(case_obj.story)
        allure.dynamic.title(case_obj.title)

        # 执行用例
        if hasattr(case_obj, '__data_row__'):
            # 数据驱动用例
            logger.info(f"数据驱动用例 - YAML路径: {yamp_path}")
            standard_case_flow_ddt(case_obj)
        else:
            # 非数据驱动用例
            if isinstance(caseinfo, list):
                # 流程用例
                logger.info(f"流程用例 - YAML路径: {yamp_path}")
                for case in caseinfo:
                    case_obj = verify_yaml(case)
                    standard_case_flow_ddt(case_obj)
            else:
                # 单接口用例
                logger.info(f"单接口用例 - YAML路径: {yamp_path}")
                standard_case_flow_ddt(case_obj)

    return func

# 循环获取所有yaml文件，一个文件生成一个测试用例，然后动态添加到测试类
testcases_path = Path(__file__).parent
yaml_case_list = testcases_path.glob("**/*.yaml")
for yamp_path in yaml_case_list:
    setattr(TestAllCase, "test_" + yamp_path.stem, create_test_case(yamp_path))
#     # stem方法获取除后缀的文件名
# for y in yaml_case_list:
#     print(y,y.stem)
