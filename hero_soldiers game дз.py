"""
В некой игре-стратегии есть солдаты и герои. У всех есть свойство, содержащее уникальный номер объекта, и свойство, в котором 
хранится принадлежность команде. У солдат есть метод "иду за героем", который в качестве аргумента принимает объект типа "герой". 
У героев есть метод увеличения собственного уровня. 
В основной ветке программы создается по одному герою для каждой команды. В цикле генерируются объекты-солдаты. Их принадлежность 
команде определяется случайно. Солдаты разных команд добавляются в разные списки.Измеряется длина списков солдат 
противоборствующих команд и выводится на экран. У героя, принадлежащего команде с более длинным списком, увеличивается уровень. 
Отправьте одного из солдат первого героя следовать за ним. Выведите на экран идентификационные номера этих двух юнитов.
"""
import random

class Unit:
    ID = 0  
    def __init__(self, team):
        Unit.ID += 1
        self.id = Unit.ID
        self.team = team

class Hero(Unit):
    def __init__(self, team):
        super().__init__(team)
        self.level = 1

    def level_up(self):
        self.level += 1

class Soldier(Unit):
    def __init__(self, team):
        super().__init__(team)
        self.hero = None

    def follow_hero(self, hero):
        self.hero = hero

hero1 = Hero(team="1")
hero2 = Hero(team="2")

soldiers1 = []
soldiers2 = []

num_soldiers = 6
for _ in range(num_soldiers):
    team_choice = random.choice([1, 2])
    if team_choice == 1:
        s = Soldier(team="1")
        soldiers1.append(s)
    else:
        s = Soldier(team="2")
        soldiers2.append(s)

print(f"Длина списка солдат команды 1: {len(soldiers1)}")
print(f"Длина списка солдат команды 2: {len(soldiers2)}")

if len(soldiers1) > len(soldiers2):
    hero1.level_up()
    hero_to_follow = hero1
elif len(soldiers2) > len(soldiers1):
    hero2.level_up()
    hero_to_follow = hero2
else:
    hero_to_follow = None


if soldiers1:
    soldier_to_follow = soldiers1[0]
    soldier_to_follow.follow_hero(hero1)


if hero_to_follow:
    print(f"Идентификатор героя: {hero_to_follow.id}")
    print(f"Идентификатор солдата: {soldier_to_follow.id}")
else:
    print("Герой не выбран")

