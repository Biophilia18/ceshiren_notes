"""
# -*- coding: utf-8 -*-
@File    : flask_chapter.py
@Author  : admin1
@Date    : 2025/6/18 10:48
@Description : 
"""

from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Home page ,主页"


@app.route("/about")
def about():
    return "About page,关于信息"


@app.route("/user/<username>")
def user(username):
    return f"User {username} is logging in and using...."


@app.route("/user_access/<int:user_access>")
def user_access(user_access):
    return f"User access is {user_access}..."


@app.route("/path/<path:sub_path>")
def path(sub_path):
    return f"Subpath is {sub_path} ...."


if __name__ == '__main__':
    app.run()