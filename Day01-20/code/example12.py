"""
函数应用实战

Version: 1.0
Author: 骆昊
"""

import random
import string


# 例1：生成随机验证码
ALL_CHARS = string.digits + string.ascii_letters


def generate_code(*, code_len=4):
    """
    生成指定长度的验证码
    :param code_len: 验证码的长度（默认4个字符）
    :return: 由大小写英文字母和数字构成的随机验证码字符串
    """
    return ''.join(random.choices(ALL_CHARS, k=code_len))


print('生成5组验证码：')
for _ in range(5):
    print(generate_code())

print('\n生成3组6位验证码：')
for _ in range(3):
    print(generate_code(code_len=6))


# 例2：判断质数
def is_prime(num: int) -> bool:
    """判断一个正整数是不是质数"""
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


primes = [num for num in range(2, 50) if is_prime(num)]
print(f'\n50以内的质数：{primes}')


# 例3：最大公约数和最小公倍数
def gcd(x: int, y: int) -> int:
    """求最大公约数（欧几里得算法）"""
    while y:
        x, y = y, x % y
    return x


def lcm(x: int, y: int) -> int:
    """求最小公倍数"""
    return x * y // gcd(x, y)


print(f'\ngcd(12, 18) = {gcd(12, 18)}')  # 6
print(f'lcm(4, 6) = {lcm(4, 6)}')        # 12


# 例4：回文字符串判断
def is_palindrome(text: str) -> bool:
    """判断是否为回文字符串"""
    clean = ''.join(c.lower() for c in text if c.isalnum())
    return clean == clean[::-1]


test_strings = ['racecar', 'hello', 'A man a plan a canal Panama', '121']
for s in test_strings:
    print(f'"{s}" 是回文：{is_palindrome(s)}')


# 例5：汉诺塔
def hanoi(n: int, src: str, dst: str, mid: str) -> None:
    """汉诺塔递归解法"""
    if n == 1:
        print(f'{src} -> {dst}')
        return
    hanoi(n - 1, src, mid, dst)
    print(f'{src} -> {dst}')
    hanoi(n - 1, mid, dst, src)


print('\n3层汉诺塔的移动步骤：')
hanoi(3, 'A', 'C', 'B')
