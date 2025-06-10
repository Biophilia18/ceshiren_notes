import os.path

import yaml


class Book:
    """
    编号: bid
    书名: name
    价格: price
    简介: summary
    """

    def __init__(self, bid: str, name: str, price: int, summary: str):
        """初始化图书对象"""
        self.bid = bid
        self.name = name
        self.price = price
        self.summary = summary

    def __str__(self):
        """返回图书信息用于打印"""
        return f"编号：{self.bid},书名：《{self.name}》，价格：{self.price}，简介：{self.summary}"


class BookManagement:
    """图书管理类"""

    def __init__(self):
        self.books = []
        self.load_data()

    def __menu(self):
        print("*" * 30)
        print("*      图书管理系统           *")
        print("* 1. 添加新图书信息           *")
        print("* 2. 通过编号修改图书信息      *")
        print("* 3. 通过编号删除图书信息      *")
        print("* 4. 通过书名删除图书信息      *")
        print("* 5. 通过编号查询图书信息      *")
        print("* 6. 通过书名查询图书信息      *")
        print("* 7. 显示所有图书信息         *")
        print("* 8. 退出系统                *")
        print("*" * 30)

        while True:
            option = input("输入编号以选择操作功能：")
            if option.isdigit() and 1 <= int(option) <= 8:
                return int(option)
            print("输入无效，请输入1-8的数字选择对应功能")

    def __get_bid(self):
        while True:
            bid = input("请输入图书编号：").strip()
            if bid:
                return bid
            print("编号不能为空，请重新输入")

    def __get_name(self):
        while True:
            name = input("请输入图书名称：").strip()
            if name:
                return name
            print("名称不能为空，请重新输入")

    def __get_price(self):
        while True:
            price = input("请输入价格：").strip()
            if price.isdigit() and int(price) > 0:
                return int(price)
            print("价格必须是正整数，请重新输入")

    def __get_summary(self):
        return input("请输入图书简介：").strip()

    def add_book(self, bid, name, price, summary):
        # bid = self.__get_bid()
        for book in self.books:
            if book.bid == bid:
                print("图书编号已存在，添加失败")
                return "添加失败"
        # name = self.__get_name()
        # price = self.__get_price()
        # summary = self.__get_summary()

        new_book = Book(bid, name, price, summary)
        self.books.append(new_book)
        print(f"图书《{name}》-编号为{bid}添加成功！")
        return "添加成功"

    def modify_book_by_id(self, bid, new_name, new_price, new_sum):
        # bid = self.__get_bid()

        for book in self.books:
            if book.bid == bid:
                print(f"找到图书：{book.name}-{book.bid}")

                # new_name = input(f"请输入新书名（当前-> {book.name}）").strip()
                if new_name:
                    book.name = new_name

                while True:
                    # new_price = input(f"请输入新价格（当前-> {book.price} ").strip()
                    if not new_price:
                        break
                    if new_price.isdigit() and int(new_price) > 0:
                        book.price = int(new_price)
                        break
                    print("价格必须是大于0的正整数")

                # new_sum = input(f"请输入新简介（当前-> {book.summary} ").strip()
                if new_sum:
                    book.summary = new_sum
                print("修改图书信息成功")
                return "修改成功"
        print(f"未找到编号为{bid}的图书")
        return "修改失败"

    def delete_book_by_id(self,bid):

        for book in self.books:
            if book.bid == bid:
                # confirm = input(f"确认删除图书：《{book.name}》--{book.bid}吗? (y/n)")
                # if confirm == 'y':
                self.books.remove(book)
                print("删除成功")
                return "删除成功"
                # print("取消删除")
                # return "删除失败"
        print(f"未找到编号为{bid}的图书")
        return "删除失败"

    def delete_book_by_name(self, name):
        # name = self.__get_name()
        deleted = False
        for i in range(len(self.books) - 1, -1, -1):
            if self.books[i].name == name:
                # confirm = input(f"确认删除图书：《{self.books[i].name}》-- {self.books[i].bid}吗? (y/n)")
                # if confirm == 'y':
                del self.books[i]
                deleted = True
        if deleted:
            print(f"已删除名为《{name}》的所有图书")
            return "删除成功"
        print(f"未找到名为《{name}》的图书")
        return "删除失败"

    def query_book_by_id(self, bid):
        # bid = self.__get_bid()
        for book in self.books:
            if book.bid == bid:
                print(f"图书信息：{book}")
                return "查询成功"
        print(f"未找到编号为{bid}的图书")
        return "查询失败"

    def query_book_by_name(self, name):
        # name = self.__get_name()
        for book in self.books:
            if book.name == name:
                print(f"图书信息：\n{book}")
                return "查询成功"
        print(f"未找到名称为{name}的图书")
        return "查询失败"

    def show(self):
        if not self.books:
            print("暂无图书信息")
            return False
        print("所有图书信息如下：")
        print("*" * 30)
        for book in self.books:
            print(book)
        print("*" * 30)
        return True

    def save_data(self):
        data = []
        for book in self.books:
            data.append({
                "bid": book.bid,
                "name": book.name,
                "price": book.price,
                "summary": book.summary
            })
        try:
            with open("books_data.yaml", "w", encoding="utf-8") as f:
                yaml.safe_dump(data, f, allow_unicode=True)
            print("数据已存储到本地文件 -> books_data.yaml")
            return True
        except Exception as e:
            print(f"保存数据失败：{str(e)}")
            return False

    def load_data(self):
        if not os.path.exists("books_data.yaml"):
            print("书籍文件不存在")
            return False
        try:
            with open("books_data.yaml", "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            if data is None:
                print("文件为空，没有加载数据")
                return False
            self.books.clear()

            for items in data:
                self.books.append(
                    Book(items['bid'],
                         items['name'],
                         items['price'],
                         items['summary'])
                )
            print(f"成功加载{len(data)}本图书信息")
            return True
        except Exception as e:
            print(f"数据加载失败：{str(e)}")
            return False

    def manage(self):
        print("欢迎使用图书管理系统")
        while True:
            opt = self.__menu()
            if opt == 1:
                self.add_book()
            elif opt == 2:
                self.modify_book_by_id()
            elif opt == 3:
                self.delete_book_by_id()
            elif opt == 4:
                self.delete_book_by_name()
            elif opt == 5:
                self.query_book_by_id()
            elif opt == 6:
                self.query_book_by_name()
            elif opt == 7:
                self.show()
            elif opt == 8:
                self.save_data()
                print("感谢使用图书管理系统！")
                break
            input("\n按回车键继续。。。")


if __name__ == '__main__':
    bks_mng = BookManagement()
    bks_mng.manage()
