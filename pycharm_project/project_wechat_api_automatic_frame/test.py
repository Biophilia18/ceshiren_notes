"""
# -*- coding: utf-8 -*-
@File    : test.py
@Author  : admin1
@Date    : 2025/7/23 11:41
@Description : 
"""
import jsonpath_ng
import requests
import yaml

CORPID = "wwec205a317a6fa9af"
CORPSECRET = "aN6o9QVwd-ZytR3OpCf9gEVMRgt4zEhxmTrfmHAw6jw"


def read_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


class TestApi:

    def test_get_token(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/gettoken"
        params = {
            "corpid": CORPID,
            "corpsecret": CORPSECRET
        }
jsonpath_ng.parse()