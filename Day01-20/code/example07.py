"""
常用数据结构之元组

Version: 1.0
Author: 骆昊
"""

# 创建元组
t1 = (1, 2, 3)
t2 = ('hello', 'world')
t3 = (1,)        # 单元素元组（注意逗号）
t4 = 1, 2, 3     # 不加括号也是元组

print(type(t1))  # <class 'tuple'>
print(type(t3))  # <class 'tuple'>

# 元组不可变（不能修改元素）
# t1[0] = 10  # TypeError: 'tuple' object does not support item assignment

# 元组的索引和切片
coords = (10, 20, 30)
x, y, z = coords       # 元组解包
print(f'x={x}, y={y}, z={z}')  # x=10, y=20, z=30

# 函数返回多个值（本质是元组）
def divmod_custom(a, b):
    """返回商和余数"""
    return a // b, a % b

quotient, remainder = divmod_custom(17, 5)
print(f'17 ÷ 5 = {quotient} 余 {remainder}')  # 17 ÷ 5 = 3 余 2

# 元组和列表的互转
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(my_tuple)          # (1, 2, 3, 4, 5)
print(list(my_tuple))    # [1, 2, 3, 4, 5]

# 元组常用操作
t = (1, 2, 3, 2, 4, 2)
print(t.count(2))        # 3（2出现的次数）
print(t.index(3))        # 2（3第一次出现的位置）
print(len(t))            # 6
print(max(t))            # 4
print(min(t))            # 1

# 嵌套元组（坐标点示例）
points = ((1, 2), (3, 4), (5, 6))
for point in points:
    px, py = point
    print(f'点({px}, {py})')
