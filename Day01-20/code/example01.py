"""
变量和数据类型

Version: 1.0
Author: 骆昊
"""

# 整数类型
a = 10
b = 100
print(type(a), type(b))  # <class 'int'> <class 'int'>

# 浮点类型
c = 3.14
d = 1.2e5
print(type(c), type(d))  # <class 'float'> <class 'float'>

# 字符串类型
e = 'hello'
f = "world"
g = """
这是一个
多行字符串
"""
print(type(e))  # <class 'str'>

# 布尔类型
h = True
i = False
print(type(h))  # <class 'bool'>

# 变量赋值和类型转换
x = 100
y = float(x)
z = str(x)
print(x, y, z)  # 100 100.0 100
print(type(x), type(y), type(z))  # <class 'int'> <class 'float'> <class 'str'>

# 使用input获取用户输入
# name = input('你的名字：')
# age = int(input('你的年龄：'))

# 打印不同类型的值
name = '骆昊'
age = 40
height = 1.75
print(f'姓名：{name}')
print(f'年龄：{age}')
print(f'身高：{height:.2f}米')
