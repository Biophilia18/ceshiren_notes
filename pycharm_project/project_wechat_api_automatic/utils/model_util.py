"""
# -*- coding: utf-8 -*-
@File    : model_util.py
@Author  : admin1
@Date    : 2025/7/21 18:19
@Description : 校验yaml用例格式
"""
from dataclasses import dataclass


@dataclass
class CaseInfo:
    """用例格式校验"""
    feature: str
    story: str
    title: str
    request: str
    validate: dict
    extract: dict = None

def verify_yaml(caseinfo:dict):
    try:
        required_fields = ["feature", "story", "title", "request"]
        for field in required_fields:
            if field not in caseinfo:
                raise ValueError(f"缺少必要字段：{field}")
        request_fields = ["url","method"]
        for field in request_fields:
            if field not in request_fields:
                raise ValueError(f"request中缺少必要字段：{field}")
        new_caseinfo = CaseInfo(**caseinfo)
        return new_caseinfo
    except Exception as e:
        raise ValueError(f"不符合YAML用例规范，字段类型错误：{str(e)}")

if __name__ == '__main__':
    a = {'feature': '公众号模块',
         'story': '获取鉴权码接口',
         'title': '验证获取鉴权码接口成功返回',
         'request': {'method': 'post',
                     'url': 'https://api.weixin.qq.com/cgi-bin/media/uploadimg',
                     'params': {'access_token': ''},
                     'data': {'media': 'D:\\1.png'}},
         'validate': None}
    new = verify_yaml(a)
    print(new)