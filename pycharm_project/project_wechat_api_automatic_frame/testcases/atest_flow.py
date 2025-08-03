"""
# -*- coding: utf-8 -*-
@File    : atest_flow.py
@Author  : admin1
@Date    : 2025/7/23 11:41
@Description : 
"""
import jsonpath
import jsonpath_ng
import requests
import yaml

from project_wechat_api_automatic_frame.commons.request_util import RequestUtil
from project_wechat_api_automatic_frame.commons.yaml_util import write_yaml, read_yaml_by_key

CORPID = "wwec205a317a6fa9af"
CORPSECRET = "aN6o9QVwd-ZytR3OpCf9gEVMRgt4zEhxmTrfmHAw6jw"


def read_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


ru = RequestUtil()


class TestApi:
    token = ""
    depart_id = ''
    depart_lst = []

    def test_get_token(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/gettoken"
        params = {
            "corpid": CORPID,
            "corpsecret": CORPSECRET
        }
        ret = ru.send_all_request(method="get", url=url, params=params)
        print(ret.json())
        val_lst = jsonpath.jsonpath(ret.json(), "$.access_token")
        write_yaml({"access_token": val_lst[0]})

    def test_get_depart_lst(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/department/simplelist"
        params = {
            "access_token": read_yaml_by_key("access_token")
        }
        ret = ru.send_all_request(method="get", url=url, params=params)
        print(ret.json())
        val_lst = jsonpath.jsonpath(ret.json(), "$..id")
        for i in range(len(val_lst)):
            write_yaml({f"id{i}": val_lst[i]})
        print(f"部门id列表：{val_lst}")

    def test_create(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/department/create"
        params = {
            "access_token": read_yaml_by_key("access_token")
        }
        data = {
            "name": "乱来设计验室",
            "parentid": 1
        }
        ret = ru.send_all_request(method="post", url=url, params=params, json=data)
        print(ret.json())
        val_lst = jsonpath.jsonpath(ret.json(), "$.id")
        val_lst2 = jsonpath.jsonpath(ret.json(), "$.errmsg")
        write_yaml({"deaprt_id": val_lst[0]})
        print(f"请求结果：{val_lst2[0]}")

    def test_update(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/department/update"
        params = {
            "access_token": read_yaml_by_key("access_token")
        }
        data = {
            "name": "乱来设计实验室_修改后",
            "id": read_yaml_by_key("deaprt_id")
        }
        ret = ru.send_all_request(method="post", url=url, params=params, json=data)

        val_lst2 = jsonpath.jsonpath(ret.json(), "$.errmsg")
        print(ret.json())

        print(f"请求结果：{val_lst2[0]}")

    def test_delete(self):
        url = "https://qyapi.weixin.qq.com/cgi-bin/department/delete"
        params = {
            "access_token": read_yaml_by_key("access_token"),
            "id": read_yaml_by_key("deaprt_id")
        }
        ret = ru.send_all_request(method="get", url=url, params=params)
        print(ret.json())
        val_lst2 = jsonpath.jsonpath(ret.json(), "$.errmsg")

        print(f"请求结果：{val_lst2[0]}")

    def test_random(self):
        url = "https://www.google.com/search"
        params = {"q": "music"}
        ret = ru.send_all_request(method="get", url=url, params=params)
        print(ret.status_code)

    def test_my_weather(self):
        url = "https://kf5u9vd526.re.qweatherapi.com/v7/weather/now"
        par = {
            "location": "104.06,30.49",
            "key": "ae3ef813f82848fe9f6310a8d400677f"
        }
        ret = ru.send_all_request(method="get", url=url, params=par)
        print(ret.json())
