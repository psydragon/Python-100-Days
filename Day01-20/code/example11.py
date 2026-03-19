"""
函数和模块

Version: 1.0
Author: 骆昊
"""

import math
import random


# 定义函数（基本语法）
def greet(name):
    """打招呼"""
    print(f'你好，{name}！')


greet('骆昊')   # 你好，骆昊！


# 带返回值的函数
def add(a, b):
    """两数求和"""
    return a + b


result = add(3, 5)
print(f'3 + 5 = {result}')  # 3 + 5 = 8


# 带默认参数的函数
def power(base, exp=2):
    """求幂（默认求平方）"""
    return base ** exp


print(power(3))      # 9（默认exp=2）
print(power(2, 10))  # 1024


# 可变参数
def calc_sum(*args):
    """求任意多个数的和"""
    return sum(args)


print(calc_sum(1, 2, 3))        # 6
print(calc_sum(1, 2, 3, 4, 5))  # 15


# 关键字参数
def make_info(**kwargs):
    """构建个人信息"""
    for key, value in kwargs.items():
        print(f'{key}: {value}')


make_info(name='骆昊', age=40, city='成都')


# 函数注解（类型提示）
def is_prime(num: int) -> bool:
    """判断一个正整数是否为质数"""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


print(f'\n7是质数：{is_prime(7)}')    # True
print(f'10是质数：{is_prime(10)}')   # False


# 使用标准库模块
print(f'\nπ = {math.pi:.4f}')
print(f'e = {math.e:.4f}')
print(f'√2 = {math.sqrt(2):.4f}')

random.seed(42)
print(f'随机整数(1-10)：{random.randint(1, 10)}')
print(f'随机浮点数：{random.random():.4f}')

items = ['apple', 'banana', 'cherry']
random.shuffle(items)
print(f'随机打乱：{items}')
print(f'随机选择：{random.choice(items)}')
