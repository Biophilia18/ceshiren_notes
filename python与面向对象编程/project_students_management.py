students = []


def menu():
    print("*****************************")
    print("*      学生管理系统            *")
    print("* 1. 添加新学生信息            *")
    print("* 2. 通过学号修改学生信息       *")
    print("* 3. 通过学号删除学生信息       *")
    print("* 4. 通过姓名删除学生信息       *")
    print("* 5. 通过学号查询学生信息       *")
    print("* 6. 通过姓名查询学生信息       *")
    print("* 7. 显示所有学生信息          *")
    print("* 8. 退出系统                 *")
    print("*****************************")

    option = int(input("输入编号以选择操作功能："))
    return option


def get_id():
    s_id = input("请输入学号：")
    return s_id


def get_name():
    name = input("请输入姓名：")
    return name


def get_age():
    age = input("请输入年龄：")
    if age.isdigit() and int(age) in range(1, 100):
        return int(age)
    else:
        print("输入无效，请输入数字")


def get_gender():
    gender = input("请输入性别，'male' or 'female'")
    return gender


def add_student(s_id, name, age, gender):
    print(f"学号：{s_id}，姓名：{name}，年龄：{age}")
    for s in students:
        if s["s_id"] == s_id:
            print("学号已存在，添加失败")
            return "添加失败"
    else:
        stu = {"s_id": s_id, "name": name, "age": age, "gender": gender}
        students.append(stu)
        print("学生信息添加成功")
        return "添加成功"


def modify_student_by_id(s_id):
    for s in students:
        if s["s_id"] == s_id:
            s["name"] = get_name()
            s["age"] = get_age()
            s["gender"] = get_gender()
            print("修改成功")
            return "修改成功"
        else:
            print(f"未查询到学号为{s_id}的学生信息")
            return "修改失败"


def delete_student_by_id(s_id):
    for s in students:
        if s["s_id"] == s_id:
            students.remove(s)
            print("删除成功")
            return "删除成功"
        else:
            print(f"未查询到学号为{s_id}的学生信息")
            return "删除失败"


def delete_student_by_name(name):
    ss = []
    for s in students:
        if s['name'] == name:
            ss.append(s)
    if len(ss) > 0:
        for s in ss:
            students.remove(s)
            print(f"学号为{s['s_id']}的学生信息删除成功")
        else:
            print(f"共删除{len(ss)}个学生")
            return "删除成功"
    else:
        print(f"姓名为{name}的学生不存在")
        return "删除失败"


def query_student_by_id(s_id):
    for s in students:
        if s["s_id"] == s_id:
            print(f"学号{s_id}学生信息如下:")
            print(f"学号：{s_id}，姓名：{s['name']}，年龄：{s['age']}")
            return "查询成功"
        else:
            print(f"学号{s_id}学生不存在")
            return "查询失败"


def query_student_by_name(name):
    ss = []
    for s in students:
        if s['name'] == name:
            ss.append(s)
    if len(ss) > 0:
        print("学生信息如下：")
        for s in ss:
            print(f"学号：{s['s_id']}，姓名：{s['name']}，年龄：{s['age']}")
        return "查询成功"
    else:
        print(f"姓名为{name}的学生不存在")
        return "查询失败"


def show_all_infos():
    print("所有学生信息如下：")
    for s in students:
        print(f"学号：{s['s_id']}，姓名：{s['name']}，年龄：{s['age']}")


def student_manager():
    while True:
        opt = menu()

        if opt and opt in range(1, 9):
            # print(f"范围内1-8,实际输入：{opt}")
            match opt:
                case 1:
                    add_student(get_id(), get_name(), get_age(), get_gender())
                case 2:
                    modify_student_by_id(get_id())
                case 3:
                    delete_student_by_id(get_id())
                case 4:
                    delete_student_by_name(get_name())
                case 5:
                    query_student_by_id(get_id())
                case 6:
                    query_student_by_name(get_name())
                case 7:
                    show_all_infos()
                case 8:
                    print("感谢使用学生系统，再见！")
                    break

        else:
            print("无效输入，请按序号合法输入选择功能")


if __name__ == '__main__':
    student_manager()
