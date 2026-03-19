"""
函数使用进阶 - 高阶函数

Version: 1.0
Author: 骆昊
"""

import operator
from functools import reduce


# 高阶函数：将函数作为参数传入
def calc(init_value, op_func, *args, **kwargs):
    """通用计算函数"""
    items = list(args) + list(kwargs.values())
    result = init_value
    for item in items:
        if type(item) in (int, float):
            result = op_func(result, item)
    return result


print(calc(0, operator.add, 1, 2, 3, 4, 5))  # 15
print(calc(1, operator.mul, 1, 2, 3, 4, 5))  # 120


# 内置高阶函数 filter 和 map
def is_even(num):
    """判断num是不是偶数"""
    return num % 2 == 0


def square(num):
    """求平方"""
    return num ** 2


old_nums = [35, 12, 8, 99, 60, 52]
even_nums = list(filter(is_even, old_nums))
print(f'偶数：{even_nums}')             # [12, 8, 60, 52]
squared = list(map(square, even_nums))
print(f'偶数的平方：{squared}')          # [144, 64, 3600, 2704]


# lambda表达式（匿名函数）
add = lambda x, y: x + y
print(add(3, 5))                        # 8

nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort(key=lambda x: -x)            # 按降序排列
print(f'降序排列：{nums}')

students = [('Alice', 85), ('Bob', 92), ('Charlie', 78)]
students.sort(key=lambda s: s[1], reverse=True)
print(f'按成绩排序：{students}')         # [('Bob', 92), ('Alice', 85), ('Charlie', 78)]


# reduce函数（累积计算）
nums = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, nums)
product = reduce(lambda x, y: x * y, nums)
print(f'累加：{total}')    # 15
print(f'累积：{product}')  # 120


# 闭包
def make_multiplier(factor):
    """返回一个乘以factor的函数"""
    def multiplier(num):
        return num * factor
    return multiplier


double = make_multiplier(2)
triple = make_multiplier(3)
print(f'double(5) = {double(5)}')  # 10
print(f'triple(5) = {triple(5)}')  # 15


# 装饰器
def log_decorator(func):
    """记录函数调用的装饰器"""
    def wrapper(*args, **kwargs):
        print(f'调用函数：{func.__name__}')
        result = func(*args, **kwargs)
        print(f'函数返回：{result}')
        return result
    return wrapper


@log_decorator
def add_numbers(a, b):
    return a + b


add_numbers(3, 5)
