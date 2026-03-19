"""
分支结构

Version: 1.0
Author: 骆昊
"""

# BMI计算器（if-elif-else分支）
height = 1.75  # 单位：米
weight = 68    # 单位：千克
bmi = weight / height ** 2
print(f'BMI = {bmi:.1f}')
if bmi < 18.5:
    print('体重过轻')
elif bmi < 24:
    print('正常范围')
elif bmi < 27:
    print('体重过重')
else:
    print('肥胖')

# 百分制成绩转换成等级（if-elif-else）
score = 85
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'
print(f'成绩 {score} 对应等级：{grade}')  # 成绩 85 对应等级：B

# 使用match-case语句（Python 3.10+）
day = 3
match day:
    case 1:
        print('星期一')
    case 2:
        print('星期二')
    case 3:
        print('星期三')
    case 4:
        print('星期四')
    case 5:
        print('星期五')
    case 6 | 7:
        print('周末')
    case _:
        print('无效的天数')

# 判断闰年
year = 2024
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f'{year}年是闰年')
else:
    print(f'{year}年不是闰年')
