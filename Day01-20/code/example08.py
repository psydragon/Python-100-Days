"""
常用数据结构之字符串

Version: 1.0
Author: 骆昊
"""

# 字符串基本操作
s = 'Hello, Python!'
print(len(s))          # 14
print(s[0])            # H
print(s[-1])           # !
print(s[7:13])         # Python
print(s.upper())       # HELLO, PYTHON!
print(s.lower())       # hello, python!

# 字符串方法
text = '  hello world  '
print(text.strip())             # 'hello world'（去除两端空白）
print(text.lstrip())            # 'hello world  '（去除左边空白）
print(text.rstrip())            # '  hello world'（去除右边空白）

sentence = 'Python is great, Python is fun'
print(sentence.replace('Python', 'Java'))  # Java is great, Java is fun
print(sentence.count('Python'))            # 2
print(sentence.find('great'))             # 10
print(sentence.startswith('Python'))      # True
print(sentence.endswith('fun'))           # True

# 字符串分割和连接
csv_line = 'apple,banana,cherry,date'
fruits = csv_line.split(',')
print(fruits)                             # ['apple', 'banana', 'cherry', 'date']
print(' | '.join(fruits))                 # apple | banana | cherry | date

# 格式化字符串（f-string）
name = '骆昊'
age = 40
pi = 3.14159
print(f'姓名：{name}，年龄：{age}')
print(f'π ≈ {pi:.2f}')          # π ≈ 3.14
print(f'{1000000:,}')            # 1,000,000（千分位分隔符）
print(f'{0.75:.1%}')             # 75.0%

# 字符串判断方法
print('hello123'.isalnum())      # True（全是字母或数字）
print('hello'.isalpha())         # True（全是字母）
print('12345'.isdigit())         # True（全是数字）
print('Hello'.isupper())         # False
print('hello'.islower())         # True

# 字符串反转
s = 'Python'
print(s[::-1])                   # nohtyP

# 统计字符频率
text = 'hello world'
freq = {}
for char in text:
    if char != ' ':
        freq[char] = freq.get(char, 0) + 1
print(freq)
