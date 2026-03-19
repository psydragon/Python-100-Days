"""
面向对象编程进阶 - 继承和多态

Version: 1.0
Author: 骆昊
"""


class Person:
    """人类（基类）"""

    def __init__(self, name: str, age: int):
        self._name = name   # 受保护的属性（约定不直接访问）
        self._age = age

    @property
    def name(self) -> str:
        return self._name

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        if 0 <= value <= 150:
            self._age = value
        else:
            raise ValueError('年龄必须在0到150之间')

    def eat(self) -> None:
        print(f'{self._name}正在吃东西.')

    def __str__(self) -> str:
        return f'{self.__class__.__name__}(name={self._name}, age={self._age})'


class Student(Person):
    """学生类（继承自Person）"""

    def __init__(self, name: str, age: int, student_id: str):
        super().__init__(name, age)
        self._student_id = student_id

    @property
    def student_id(self) -> str:
        return self._student_id

    def study(self, course_name: str) -> None:
        """学习"""
        print(f'{self._name}（学号：{self._student_id}）正在学习{course_name}.')


class Teacher(Person):
    """教师类（继承自Person）"""

    def __init__(self, name: str, age: int, title: str):
        super().__init__(name, age)
        self._title = title

    def teach(self, course_name: str) -> None:
        """授课"""
        print(f'{self._title}{self._name}正在讲授{course_name}.')


# 多态示例
class Animal:
    """动物基类"""

    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError('子类必须实现speak方法')

    def __str__(self) -> str:
        return f'{self.__class__.__name__}({self.name})'


class Dog(Animal):
    def speak(self) -> str:
        return '汪汪汪！'


class Cat(Animal):
    def speak(self) -> str:
        return '喵喵喵！'


class Duck(Animal):
    def speak(self) -> str:
        return '嘎嘎嘎！'


# 多态：不同对象对同一消息有不同的响应
animals = [Dog('旺财'), Cat('咪咪'), Duck('唐老鸭')]
for animal in animals:
    print(f'{animal} 说：{animal.speak()}')


# 测试继承和属性访问
print('\n---继承测试---')
stu = Student('张三', 20, 'S001')
teacher = Teacher('骆昊', 40, '教授')

print(stu)
print(teacher)

stu.eat()          # 继承自Person的方法
stu.study('Python')

teacher.eat()
teacher.teach('Python编程')

# 测试属性设置器
try:
    stu.age = 21
    print(f'更新年龄后：{stu}')
    stu.age = -5  # 会抛出异常
except ValueError as e:
    print(f'错误：{e}')

# isinstance 和 issubclass
print(f'\nstu 是 Student 实例：{isinstance(stu, Student)}')
print(f'stu 是 Person 实例：{isinstance(stu, Person)}')
print(f'Student 是 Person 的子类：{issubclass(Student, Person)}')
