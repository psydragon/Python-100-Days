"""
面向对象编程应用 - 扑克游戏和工资结算系统

Version: 1.0
Author: 骆昊
"""

import random
from enum import Enum


# 例1：扑克游戏
class Suite(Enum):
    """花色（枚举）"""
    SPADE, HEART, CLUB, DIAMOND = range(4)


class Card:
    """牌"""

    def __init__(self, suite: Suite, face: int):
        self.suite = suite
        self.face = face

    def __repr__(self) -> str:
        suites = '♠♥♣♦'
        faces = ['', 'A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return f'{suites[self.suite.value]}{faces[self.face]}'

    def __lt__(self, other: 'Card') -> bool:
        if self.suite == other.suite:
            return self.face < other.face
        return self.suite.value < other.suite.value


class Poker:
    """扑克"""

    def __init__(self):
        self.cards = [Card(suite, face)
                      for suite in Suite
                      for face in range(1, 14)]
        self.current = 0

    def shuffle(self) -> None:
        """洗牌"""
        self.current = 0
        random.shuffle(self.cards)

    def deal(self) -> Card:
        """发牌"""
        card = self.cards[self.current]
        self.current += 1
        return card

    @property
    def has_next(self) -> bool:
        """还有没有牌可以发"""
        return self.current < len(self.cards)


class Player:
    """玩家"""

    def __init__(self, name: str):
        self.name = name
        self.cards = []

    def get_one(self, card: Card) -> None:
        """摸牌"""
        self.cards.append(card)

    def arrange(self) -> None:
        """整理手上的牌"""
        self.cards.sort()


# 发牌演示
random.seed(42)
poker = Poker()
poker.shuffle()
players = [Player('东邪'), Player('西毒'), Player('南帝'), Player('北丐')]
for _ in range(13):
    for player in players:
        player.get_one(poker.deal())
for player in players:
    player.arrange()
    print(f'{player.name}: {player.cards}')


# 例2：工资结算系统
class Employee:
    """员工（抽象基类）"""

    def __init__(self, emp_id: str, name: str):
        self.emp_id = emp_id
        self.name = name

    def get_salary(self) -> float:
        """计算月薪（子类必须实现）"""
        raise NotImplementedError('子类必须实现get_salary方法')

    def __str__(self) -> str:
        return f'{self.name}（工号：{self.emp_id}）月薪：¥{self.get_salary():.2f}'


class Manager(Employee):
    """部门经理"""

    def get_salary(self) -> float:
        return 15000.0


class Programmer(Employee):
    """程序员"""

    def __init__(self, emp_id: str, name: str, working_hour: int = 0):
        super().__init__(emp_id, name)
        self.working_hour = working_hour

    def get_salary(self) -> float:
        return 200 * self.working_hour


class Salesperson(Employee):
    """销售员"""

    def __init__(self, emp_id: str, name: str, sales: float = 0):
        super().__init__(emp_id, name)
        self.sales = sales

    def get_salary(self) -> float:
        return 1800 + self.sales * 0.05


print('\n---工资结算---')
employees = [
    Manager('M001', '骆昊'),
    Programmer('P001', '王大锤', working_hour=120),
    Salesperson('S001', '白元芳', sales=50000),
]

for emp in employees:
    print(emp)
