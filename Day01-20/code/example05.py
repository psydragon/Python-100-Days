"""
分支和循环结构实战

Version: 1.0
Author: 骆昊
"""

# 例1：输出100以内的素数
print('100以内的素数：')
for num in range(2, 100):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=' ')
print()

# 例2：输出斐波那契数列前20个数
print('\n斐波那契数列前20个数：')
a, b = 0, 1
for _ in range(20):
    a, b = b, a + b
    print(a, end=' ')
print()

# 例3：找出100到999之间的水仙花数
print('\n水仙花数：')
for num in range(100, 1000):
    low = num % 10
    mid = num // 10 % 10
    high = num // 100
    if num == low ** 3 + mid ** 3 + high ** 3:
        print(num, end=' ')
print()

# 例4：正整数的反转
num = 12389
reversed_num = 0
while num > 0:
    reversed_num = reversed_num * 10 + num % 10
    num //= 10
print(f'\n12389反转后：{reversed_num}')  # 98321

# 例5：完美数
# 完美数是指其所有真因子（除了本身以外的因子）之和等于它本身
print('\n1到1000之间的完美数：')
for num in range(2, 1001):
    factors_sum = 1
    for factor in range(2, int(num ** 0.5) + 1):
        if num % factor == 0:
            factors_sum += factor
            if factor != num // factor:
                factors_sum += num // factor
    if factors_sum == num:
        print(num, end=' ')
print()
