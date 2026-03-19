"""
常用数据结构之列表

Version: 1.0
Author: 骆昊
"""

# 创建列表
names = ['骆昊', '王大锤', '白元芳', '狄仁杰']
nums = [1, 2, 3, 4, 5]
mixed = [100, 'hello', True, 3.14]

# 访问列表元素（索引和切片）
print(names[0])    # 骆昊
print(names[-1])   # 狄仁杰
print(names[1:3])  # ['王大锤', '白元芳']

# 列表的常用方法
nums.append(6)           # 末尾添加元素
print(nums)              # [1, 2, 3, 4, 5, 6]

nums.insert(0, 0)        # 指定位置插入元素
print(nums)              # [0, 1, 2, 3, 4, 5, 6]

nums.remove(0)           # 删除指定元素
print(nums)              # [1, 2, 3, 4, 5, 6]

popped = nums.pop()      # 弹出末尾元素
print(popped, nums)      # 6 [1, 2, 3, 4, 5]

# 排序和反转
scores = [45, 78, 92, 61, 88, 55]
scores.sort()            # 原地排序
print(scores)            # [45, 55, 61, 78, 88, 92]
scores.sort(reverse=True)
print(scores)            # [92, 88, 78, 61, 55, 45]

# sorted函数（返回新列表）
new_scores = sorted(scores)
print(new_scores)        # [45, 55, 61, 78, 88, 92]

# 列表推导式
squares = [x ** 2 for x in range(1, 11)]
print(squares)           # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

even_squares = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)      # [4, 16, 36, 64, 100]

# 遍历列表
print('\n学生名单：')
for i, name in enumerate(names, 1):
    print(f'{i}. {name}')

# 常用内置函数
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print(f'\n最大值：{max(numbers)}')
print(f'最小值：{min(numbers)}')
print(f'总和：{sum(numbers)}')
print(f'元素个数：{len(numbers)}')
