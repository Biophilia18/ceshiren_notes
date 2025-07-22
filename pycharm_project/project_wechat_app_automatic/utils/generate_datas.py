"""
# -*- coding: utf-8 -*-
@File    : generate_datas.py
@Author  : admin1
@Date    : 2025/7/16 11:47
@Description : 
"""
import yaml
from faker import Faker


def generate_member_data(num_reocrd=10):
    faker = Faker('zh_CN')
    data = []
    for i in range(num_reocrd):
        data.append({
            "username": faker.name(),
            "phone": faker.phone_number()[:11],
            "email": faker.email(),
            "expected": "添加成功"
        })
    return data


def save_data_2yaml(data, filename="test_member_data.yaml"):
    with open(filename, "w", encoding='utf-8') as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)


if __name__ == '__main__':
    test_data = generate_member_data()
    save_data_2yaml(test_data)
