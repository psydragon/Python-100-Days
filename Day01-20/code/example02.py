"""
运算符和表达式

Version: 1.0
Author: 骆昊
"""

# 算术运算符
print(7 + 3)   # 10
print(7 - 3)   # 4
print(7 * 3)   # 21
print(7 / 3)   # 2.3333...
print(7 // 3)  # 2（整除）
print(7 % 3)   # 1（取模）
print(7 ** 2)  # 49（幂运算）

# 比较运算符（结果为布尔值）
print(10 > 9)    # True
print(10 < 9)    # False
print(10 >= 10)  # True
print(10 == 10)  # True
print(10 != 9)   # True

# 逻辑运算符
flag1 = True
flag2 = False
print(flag1 and flag2)  # False
print(flag1 or flag2)   # True
print(not flag1)        # False

# 赋值运算符
num = 10
num += 5   # num = num + 5
print(num)  # 15
num -= 3   # num = num - 3
print(num)  # 12
num *= 2   # num = num * 2
print(num)  # 24
num //= 5  # num = num // 5
print(num)  # 4

# 华氏温度转摄氏温度
fahrenheit = 100
celsius = (fahrenheit - 32) / 1.8
print(f'{fahrenheit}°F = {celsius:.2f}°C')  # 100°F = 37.78°C

# 计算圆的周长和面积
import math
radius = 5
perimeter = 2 * math.pi * radius
area = math.pi * radius ** 2
print(f'半径为{radius}的圆：周长 = {perimeter:.2f}，面积 = {area:.2f}')
