"""
# -*- coding: utf-8 -*-
@File    : server.py
@Author  : admin1
@Date    : 2025/7/3 11:35
@Description : 
"""
from flask import Flask, render_template, request, redirect, url_for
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
        print(stu_info, "----", name, age, gender, GPA)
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


# 修改-页面接口,修改数据
@app.route("/modify/<sid>", methods=["GET", "POST"])
def modify(sid):
    if request.method == "GET":
        cursor = db_connect.cursor()
        sql_str = f"select * from student_leolee where sid = {sid};"
        cursor.execute(sql_str)
        ret = cursor.fetchone()
        student_data = {
            "sid": ret[0],
            "name": ret[1],
            "age": ret[2],
            "gender": ret[3],
            "GPA": ret[4]
        }
        cursor.close()
        return render_template("modify.html", student=student_data)
    elif request.method == "POST":
        stu_info = request.form
        name = stu_info.get("name")
        age = stu_info.get("age")
        gender = stu_info.get("gender")
        GPA = stu_info.get("GPA")
        cursor = db_connect.cursor()
        """
        f"select * from student_leolee where sid = {sid};"形如这样直接拼接变量风险较大，容易引起SQL注入
        所以使用参数化查询
        """
        sql_str = """update student_leolee set name=%s, age=%s, gender=%s, GPA=%s where sid=%s;"""
        cursor.execute(sql_str, [name, age, gender, GPA, sid])
        db_connect.commit()
        cursor.close()
        return redirect("/")
    else:
        return "请求方法错误"


@app.route("/delete/<sid>")
def delete(sid):
    cursor = db_connect.cursor()
    sql_str = f"delete from student_leolee where sid={sid};"
    cursor.execute(sql_str)
    db_connect.commit()
    cursor.close()
    return redirect(url_for("index"))


if __name__ == '__main__':
    app.run(debug=True, port=5055)
