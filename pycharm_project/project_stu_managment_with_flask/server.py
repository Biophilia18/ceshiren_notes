"""
# -*- coding: utf-8 -*-
@File    : server.py
@Author  : admin1
@Date    : 2025/7/3 11:35
@Description : 
"""
from flask import Flask, render_template, request, redirect
from pymysql import Connect

# 创建flask实例
app = Flask(__name__)
# 数据库连接
db_connect = Connect(
    host="mysql.hogwarts.ceshiren.com",
    port=3306,
    user="stu",
    password="hogwarts_stu",
    database="hogwarts_stu",
    charset="utf8"
)


# 首页接口
@app.route("/")
def index():
    # 获取数据库游标
    cursor = db_connect.cursor()
    # 执行sql语句
    sql = "select * from student_leolee;"
    cursor.execute(sql)
    datas = cursor.fetchall()
    # print(datas)
    # 列表推导式修改数据形式
    stu_list = [{"sid": s[0], "name": s[1], "age": s[2], "gender": s[3], "GPA": s[4]} for s in datas]
    cursor.close()
    return render_template("index.html", students=stu_list)


# 添加-页面接口,添加数据接口
@app.route("/add", methods=["GET", "POST"])
def add():
    # 根据不同的请求方式，完成不同的操作
    if request.method == "GET":
        return render_template("add.html")
    elif request.method == "POST":
        # 将请求中表单数据添加到数据库
        stu_info = request.form
        name = stu_info.get("name")
        age = stu_info.get("age")
        gender = stu_info.get("gender")
        GPA = stu_info.get("GPA")
        print(stu_info,"----",name,age,gender,GPA)
        # 创建数据库游标并执行操作
        cursor = db_connect.cursor()
        sql_str = "INSERT INTO student_leolee (name, age, gender, GPA) VALUES(%s, %s, %s, %s)"
        cursor.execute(sql_str, [
            stu_info.get("name"),
            stu_info.get("age"),
            stu_info.get("gender"),
            stu_info.get("GPA")
        ])
        # name = stu_info.get("name")
        # age = stu_info.get("age")
        # gender = stu_info.get("gender")
        # GPA = stu_info.get("GPA")
        # sql_str = f"INSERT INTO student_leolee (name, age, gender, GPA) VALUES({name}, {age}, {gender}, {GPA})"
        # cursor.execute(sql_str)
        db_connect.commit()
        cursor.close()
        return redirect("/")  # redirect(url_for('index'))
    else:
        return "请求方式错误"



# 修改-页面接口
@app.route("/modify")
def modify():
    return render_template("modify.html")


if __name__ == '__main__':
    app.run(debug=True, port=5055)
