"""
# -*- coding: utf-8 -*-
@File    : requests_utils.py
@Author  : admin1
@Date    : 2025/7/23 15:13
@Description : 
"""
import requests


class RequestUtil:
    # 同一个session实现cookie自动管理
    sess = requests.session()

    def send_all_request(self, **kwargs):
        # 超时保护
        kwargs.setdefault("timeout", 10)  # 为request请求设置超时时间
        # 处理公共参数
        # common_params = {}  # 默认放空
        # # common_params = {"version": "v1.0.0.1"}
        # if common_params:
        #     # 获取用户传入的params（处理None场景）
        #     user_params = kwargs.get("params")
        #
        #     # 字典合并（Python 3.9+可用合并运算符|）
        #     merged_params = {
        #         **(user_params if user_params is not None else {}),
        #         **common_params
        #     }
        #     # 更新最终参数
        #     kwargs["params"] = merged_params
        if "files" in kwargs:
            processed_files = {}
            for file_key, file_path in kwargs['files'].items():
                # 自动处理文件路径 -> 文件对象
                try:
                    with open(file_path, "rb") as f:  # with上下文管理自动关闭
                        processed_files[file_key] = (file_path, f.read())
                except FileNotFoundError:
                    raise ValueError(f"文件不存在：{file_path}")
                except OSError as e:
                    raise IOError(f"文件读取错误：{str(e)}")
            kwargs['files'] = processed_files
        # 发送请求
        return RequestUtil.sess.request(**kwargs)


if __name__ == "__main__":
    util = RequestUtil()

    # 场景1：带用户params + 公共参数
    print("场景1：带用户参数")
    resp1 = util.send_all_request(
        method="GET",
        url="https://httpbin.org/get",
        params={"page": 1}
    )
    print(f"请求URL: {resp1.url}")  # 查看合并后的参数

    # 场景2：无params + 公共参数
    print("\n场景2：无用户参数")
    resp2 = util.send_all_request(
        method="GET",
        url="https://httpbin.org/get"
    )
    print(f"请求URL: {resp2.url}")

    # 场景3：显式传空params + 公共参数
    print("\n场景3：显式传空参数")
    resp3 = util.send_all_request(
        method="GET",
        url="https://httpbin.org/get",
        params=None  # 测试空值处理
    )
    print(f"请求URL: {resp3.url}")

    # 场景4：文件上传测试
    print("\n场景4：文件上传")
    try:
        resp4 = util.send_all_request(
            method="POST",
            url="https://httpbin.org/post",
            files={"file": "test.txt"}  # 需准备测试文件
        )
        print(f"文件上传响应: {resp4.status_code}")
    except Exception as e:
        print(f"文件异常捕获: {str(e)}")
