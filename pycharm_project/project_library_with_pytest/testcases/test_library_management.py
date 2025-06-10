"""
# -*- coding: utf-8 -*-
@File    : test_library_management.py
@Author  : admin1
@Date    : 2025/6/6 10:22
@Description : 
"""

from project_library_with_pytest.project_library_management import BookManagement


class TestLibraryManagement:
    def setup_class(self):
        self.lib_mng = BookManagement()

    def test_add_book(self):
        self.lib_mng.add_book("10100101", "py_ceshi1", "199", "简介测试—pytest")
        self.lib_mng.add_book("10100102", "py_ceshi2", "299", "简介测试—pytest-1")
        ret = self.lib_mng.add_book("10100103", "py_ceshi3", "399", "简介测试—pytest-2")
        assert ret == "添加成功"

    def test_modify_book_by_id(self):
        ret = self.lib_mng.modify_book_by_id(
            "10100101", "py_ceshi1-modify", "991", "简介测试—pytest-modify")
        assert ret == "修改成功"

    def test_delete_book_by_id(self):
        ret = self.lib_mng.delete_book_by_id("10100101")
        assert ret == "删除成功"

    def test_delete_book_by_name(self):
        ret = self.lib_mng.delete_book_by_name("py_ceshi2")
        assert ret == "删除成功"

    def test_query_book_by_id(self):
        ret = self.lib_mng.query_book_by_id("10100103")
        assert ret == "查询成功"

    def test_query_book_by_name(self):
        ret = self.lib_mng.query_book_by_name("py_ceshi3")
        assert ret == "查询成功"



