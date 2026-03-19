"""
函数高级应用 - 装饰器和偏函数

Version: 1.0
Author: 骆昊
"""

import time
from functools import wraps, partial


# 计时装饰器
def timer(func):
    """计算函数执行时间"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'{func.__name__} 执行耗时：{(end - start) * 1000:.2f}ms')
        return result
    return wrapper


@timer
def find_primes(limit):
    """找出limit以内的所有质数"""
    primes = []
    for num in range(2, limit + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes


primes = find_primes(1000)
print(f'1000以内的质数个数：{len(primes)}')


# 带参数的装饰器
def repeat(times):
    """重复执行函数times次"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)
def greet(name):
    print(f'你好，{name}！')


greet('骆昊')


# 偏函数（固定部分参数）
def power(base, exp):
    return base ** exp


square = partial(power, exp=2)   # 固定exp=2
cube = partial(power, exp=3)     # 固定exp=3

print(f'\nsquare(4) = {square(4)}')  # 16
print(f'cube(3) = {cube(3)}')        # 27

# 偏函数应用：固定进制转换
bin_to_int = partial(int, base=2)
hex_to_int = partial(int, base=16)
print(f'二进制 1010 = {bin_to_int("1010")}')    # 10
print(f'十六进制 ff = {hex_to_int("ff")}')       # 255


# 生成器函数
def fibonacci():
    """斐波那契数列生成器"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


gen = fibonacci()
fib_sequence = [next(gen) for _ in range(10)]
print(f'\n斐波那契数列前10个数：{fib_sequence}')


# 生成器表达式（节省内存）
large_sum = sum(x ** 2 for x in range(1, 1001))
print(f'1到1000的平方和：{large_sum}')
