"""
# -*- coding: utf-8 -*-
@File    : assert_util.py
@Author  : admin1
@Date    : 2025/8/3 11:47
@Description : 
"""
import copy
import pymysql

from project_wechat_api_automatic_frame.commons.log_utli import logger


class AssertUtil:
    def assert_all_case(self, res, assert_type, value):
        # 深拷贝一份响应
        cp_res = copy.deepcopy(res)
        # 把json方法改为属性
        try:
            cp_res.json = cp_res.json()
        except Exception:
            cp_res.json = {"msg": "response is not belong to json type"}
        # 循环判断断言
        for msg,expected_and_actual in value.items():
            # actual此时为表达式，未替换
            expected_val, actual = expected_and_actual[0], expected_and_actual[1]
            # # 根据属性获取实际的值
            try:
                actual_val = getattr(cp_res, actual)
            except Exception:
                actual_val = actual
            # print(f"断言信息处理：类型：{assert_type},msg:{msg}, 预期：{expected_val},实际：{actual_val}")
            # 判断断言
            match assert_type:
                case "equals":
                    assert expected_val == actual_val, msg
                    logger.info(f"【断言通过】{msg}: 预期={expected_val}, 实际={actual_val} " + "\n")
                case "contains":
                    assert expected_val in actual_val, msg
                    logger.info(f"【断言通过】{msg}: '{expected_val}' 包含于 '{actual_val}' " + "\n")

    def connect_database(self):
        try:
            self.conn = pymysql.connect(
                user="sdm723416659",
                password="Msjy123456",
                host="sdm723416659.my3w.com",
                database="sdm723416659_db",
                port=3306,
            )
            return self.conn
        except pymysql.MySQLError as e:
            print(f"Database connection error{e}")
            return None

        # 执行sql

    def excute_sql(self, sql):
        # # 创建数据库连接
        # conn = self.connect_database()
        # # 创建游标
        # cs = conn.cursor()
        # # 执行sql
        # cs.execute(sql)
        # # 取值
        # val = cs.fetchone()  # 一行
        # # 关闭资源
        # cs.close()
        # conn.close()
        # return val
        # 优化
        conn = self.connect_database()
        if conn is None:
            return None
        with conn.cursor() as cs:  # with上下文管理会自动关闭cs
            cs.execute(sql)
            val = cs.fetchone()
        conn.close()