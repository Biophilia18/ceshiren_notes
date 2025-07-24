"""
# -*- coding: utf-8 -*-
@File    : data_validate.py
@Author  : admin1
@Date    : 2025/7/23 17:39
@Description : 
"""
from dataclasses import dataclass


@dataclass
class RequestData:
    """请求数据结构校验"""
    method: str
    url: str
    params: dict = None
    json: dict = None
    # headers: Dict = None
    # data: Dict = None
    # files: Dict = None


# @dataclass
# class StepData:
#     """流程步骤数据结构校验"""
#     title: str
#     request: RequestData
#     extract: dict = None
#     validate: list = None


@dataclass
class TestCase:
    """统一用例数据结构校验"""
    # flow_case: bool
    feature: str
    story: str
    title: str
    request: RequestData

    extract: dict = None
    validate: list = None
    # 流程用例专用校验
    # steps: list[StepData] = None


def verify_yaml(case_data: dict) -> TestCase:
    """验证yaml格式并转换为TestCase对象"""
    # 必填字段检查
    required_fields = ['feature', 'story', 'title', 'request']
    for field in required_fields:
        if field not in case_data:
            raise ValueError(f"用例缺少必需字段: {field}")
    request_data = RequestData(**case_data['request'])
    return TestCase(
        feature=case_data['feature'],
        story=case_data['story'],
        title=case_data['title'],
        request=request_data,
        extract=case_data.get('extract'),
        validate=case_data.get('validate')
    )

# def verify_yaml(caseinfo: dict) -> TestCase:
#     """验证yaml格式并转换为TestCase对象"""
#     # 先处理流程用例的步骤
#     if caseinfo.get('flow_case') and caseinfo.get('steps'):
#         steps = []
#         for step in caseinfo['steps']:
#             # 确保步骤有有效的请求数据
#             if 'request' not in step:
#                 raise ValueError(f"步骤 '{step.get('title', '未命名')}' 缺少 request 字段")
#
#             step_request = RequestData(**step['request'])
#             steps.append(StepData(
#                 title=step['title'],
#                 request=step_request,
#                 extract=step.get('extract'),
#                 validate=step.get('validate')
#             ))
#         caseinfo['steps'] = steps
#
#     # 处理单接口用例的请求
#     if not caseinfo.get('flow_case') and caseinfo.get('request'):
#         caseinfo['request'] = RequestData(**caseinfo['request'])
#
#     try:
#         case = TestCase(**caseinfo)
#         if case.flow_case:
#             if not case.steps or len(case.steps) == 0:
#                 raise ValueError("流程用例必须包含steps字段")
#         else:
#             if not case.request:
#                 raise ValueError("单接口用例必须包含request字段")
#         return case
#     except Exception as e:
#         raise ValueError(f"YAML用例不符合框架规范: {str(e)}")