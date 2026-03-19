"""
循环结构

Version: 1.0
Author: 骆昊
"""

# for-in循环：遍历范围
for i in range(1, 6):
    print(i, end=' ')  # 1 2 3 4 5
print()

# 计算1到100的总和
total = 0
for i in range(1, 101):
    total += i
print(f'1到100的总和：{total}')  # 5050

# while循环：猜数字游戏（固定答案演示）
answer = 42
guess = 0
attempts = 0
numbers_to_try = [10, 50, 42]  # 演示用固定序列
for guess in numbers_to_try:
    attempts += 1
    if guess < answer:
        print(f'{guess} 太小了')
    elif guess > answer:
        print(f'{guess} 太大了')
    else:
        print(f'猜对了！答案是 {answer}，共猜了 {attempts} 次')
        break

# break和continue
print('\n1到20之间的奇数：', end='')
for num in range(1, 21):
    if num % 2 == 0:
        continue  # 跳过偶数
    print(num, end=' ')
print()

# 嵌套循环：九九乘法表
print('\n九九乘法表：')
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f'{j}×{i}={i*j}', end='\t')
    print()
