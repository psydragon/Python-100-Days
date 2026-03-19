"""
面向对象编程入门 - 类和对象

Version: 1.0
Author: 骆昊
"""


class Student:
    """学生类"""

    def __init__(self, name: str, age: int):
        """初始化方法"""
        self.name = name
        self.age = age

    def study(self, course_name: str) -> None:
        """学习方法"""
        print(f'{self.name}正在学习{course_name}.')

    def play(self) -> None:
        """玩耍方法"""
        print(f'{self.name}正在玩游戏.')

    def __str__(self) -> str:
        """字符串表示"""
        return f'Student(name={self.name}, age={self.age})'


# 创建和使用对象
stu1 = Student('骆昊', 40)
stu2 = Student('王大锤', 20)

stu1.study('Python编程')
stu2.play()

print(stu1)   # Student(name=骆昊, age=40)
print(stu2)   # Student(name=王大锤, age=20)


class Clock:
    """时钟类"""

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0):
        """初始化方法"""
        self.hour = hour
        self.minute = minute
        self.second = second

    def tick(self) -> None:
        """时钟走动一秒"""
        self.second += 1
        if self.second == 60:
            self.second = 0
            self.minute += 1
            if self.minute == 60:
                self.minute = 0
                self.hour += 1
                if self.hour == 24:
                    self.hour = 0

    def __str__(self) -> str:
        return f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'


clock = Clock(23, 59, 58)
print(f'\n初始时间：{clock}')
clock.tick()
print(f'走一秒后：{clock}')
clock.tick()
print(f'走两秒后：{clock}')
clock.tick()
print(f'走三秒后：{clock}')


class Rectangle:
    """矩形类"""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    @property
    def area(self) -> float:
        """面积（属性）"""
        return self.width * self.height

    @property
    def perimeter(self) -> float:
        """周长（属性）"""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """判断是否为正方形"""
        return self.width == self.height

    def __str__(self) -> str:
        return f'矩形({self.width} × {self.height})'


rect = Rectangle(5, 3)
print(f'\n{rect}')
print(f'面积：{rect.area}')
print(f'周长：{rect.perimeter}')
print(f'是正方形：{rect.is_square()}')

square = Rectangle(4, 4)
print(f'\n{square}')
print(f'是正方形：{square.is_square()}')
