"""
常用数据结构之集合

Version: 1.0
Author: 骆昊
"""

# 创建集合（元素唯一，无序）
s1 = {1, 2, 3, 4, 5}
s2 = {3, 4, 5, 6, 7}
s3 = set()               # 空集合（不能用{}，那是空字典）

print(type(s1))          # <class 'set'>
print(len(s1))           # 5

# 集合运算
print(s1 | s2)           # 并集：{1, 2, 3, 4, 5, 6, 7}
print(s1 & s2)           # 交集：{3, 4, 5}
print(s1 - s2)           # 差集：{1, 2}（在s1中但不在s2中）
print(s1 ^ s2)           # 对称差集：{1, 2, 6, 7}（只在一个集合中的元素）

# 集合方法
s = {1, 2, 3}
s.add(4)                 # 添加元素
print(s)                 # {1, 2, 3, 4}

s.discard(2)             # 删除元素（不存在时不报错）
print(s)                 # {1, 3, 4}

s.remove(3)              # 删除元素（不存在时报KeyError）
print(s)                 # {1, 4}

# 集合判断
print(3 in s1)           # True（成员关系测试）
print({1, 2}.issubset(s1))    # True（子集判断）
print(s1.issuperset({1, 2}))  # True（超集判断）

# 利用集合去重
nums = [1, 3, 2, 1, 4, 3, 5, 2, 6]
unique_nums = list(set(nums))
unique_nums.sort()
print(unique_nums)       # [1, 2, 3, 4, 5, 6]

# 集合推导式
squares_set = {x ** 2 for x in range(1, 11)}
print(squares_set)       # {1, 4, 9, 16, 25, 36, 49, 64, 81, 100}

# 实际应用：找出两个列表的公共元素
list1 = ['apple', 'banana', 'cherry', 'date']
list2 = ['banana', 'date', 'elderberry', 'fig']
common = set(list1) & set(list2)
print(f'公共元素：{common}')   # {'banana', 'date'}
