"""
# -*- coding: utf-8 -*-
@File    : test_api_flow.py
@Author  : admin1
@Date    : 2025/7/16 17:44
@Description : 
"""
import pytest
import requests
import os

from dotenv import load_dotenv
from project_wechat_app_automatic.utils.log_util import logger

load_dotenv()


class TestWework:
    def setup_class(self):
        # 获取access_token
        url = " https://qyapi.weixin.qq.com/cgi-bin/gettoken"
        corpid = "wwec205a317a6fa9af"
        corpsecret = "aN6o9QVwd-ZytR3OpCf9gEVMRgt4zEhxmTrfmHAw6jw"
        # 发出请求
        params = {
            "corpid": corpid,
            "corpsecret": corpsecret
        }
        res = requests.get(url, params=params)
        self.access_token = res.json().get("access_token")
        logger.info(f"获取的access_token为 {self.access_token}")

    def test_creat_department(self):
        url = f"https://qyapi.weixin.qq.com/cgi-bin/department/create?access_token={self.access_token}"
        data = {
            "name": "广州研发中心",
            "name_en": "RDGZ",
            "parentid": 1,
            "order": 1,
            "id": 2
        }
        res = requests.post(url, json=data)
        print(res.json())
    @pytest.mark.parametrize(
        "name, name_en, parentid, order, depart_id, expected",
        [
            ["上海研发","JISHU",1,3,4,0],
            ["","JISHU2",1,3,4,40058]
        ]
    )
    def test_creat_department_by_params(self, name, name_en, parentid, order, depart_id, expected):
        url = f"https://qyapi.weixin.qq.com/cgi-bin/department/create?access_token={self.access_token}"
        data = {
            "name": name,
            "name_en": name_en,
            "parentid": parentid,
            "order": order,
            "id": depart_id
        }
        res = requests.post(url,json=data)
        print(res.json())
        assert res.status_code == 200
        assert res.json().get("errcode") == expected

    def test_creat_department_exist(self):
        pass

    def test_get_env(self):
        env = os.getenv("BASE_URL")
        assert env is not None
        print(env)
