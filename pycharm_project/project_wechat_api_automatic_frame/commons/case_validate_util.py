"""
# -*- coding: utf-8 -*-
@File    : case_validate_util.py
@Author  : admin1
@Date    : 2025/7/24 18:54
@Description : 校验用例模板
"""
from dataclasses import dataclass


@dataclass
class CaseInfo:
    feature: str
    story: str
    title: str
    request: dict
    validate: dict
    data_source: dict = None
    extract: dict = None


def verify_yaml(caseinfo: dict):
    try:
        return CaseInfo(**caseinfo)
    except:
        raise ValueError("YAML用例不符合框架规范")
