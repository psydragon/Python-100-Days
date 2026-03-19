"""
常用数据结构之字典

Version: 1.0
Author: 骆昊
"""

# 创建字典
student = {'name': '骆昊', 'age': 40, 'score': 95.5}
empty_dict = {}
print(type(student))      # <class 'dict'>

# 访问字典元素
print(student['name'])    # 骆昊
print(student.get('age'))  # 40
print(student.get('gender', '未知'))  # 未知（键不存在时返回默认值）

# 修改和新增
student['score'] = 98.0   # 修改
student['gender'] = '男'   # 新增
print(student)

# 删除元素
del student['gender']
score = student.pop('score')
print(score)              # 98.0
print(student)            # {'name': '骆昊', 'age': 40}

# 遍历字典
info = {'Python': 1991, 'Java': 1995, 'C': 1972, 'Go': 2009}

print('\n语言和诞生年份：')
for lang, year in info.items():
    print(f'{lang}: {year}')

print('\n所有键：', list(info.keys()))
print('所有值：', list(info.values()))

# 字典推导式
squares = {x: x ** 2 for x in range(1, 6)}
print(f'\n平方数字典：{squares}')

# 统计词频
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
print(f'\n词频统计：{word_count}')

# 按值排序
sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
print('按频率排序：', sorted_words)

# 嵌套字典
students = {
    'stu001': {'name': '张三', 'score': 85},
    'stu002': {'name': '李四', 'score': 92},
    'stu003': {'name': '王五', 'score': 78},
}
for sid, info in students.items():
    print(f'{sid}: {info["name"]} - {info["score"]}分')
