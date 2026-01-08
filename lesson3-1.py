"""
class Character:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self):
        print(f'{self.name} наносит {self.damage} урона')    


    def info(self):

        print(f'Имя: {self.name}')
        print(f'Здоровье: {self.hp}')
        print(f'Урон: {self.damage}')




class Warrior(Character):
    def __init__(self, name, hp, damage, sword):
        super().__init__(name, hp, damage)

        self.sword = sword


    def attack(self):
        print(f'Воин {self.name} атакует алмазным мечом {self.sword} и наносит {self.damage} урона')


class Mage(Character):

    def __init__(self, name, hp, damage, mana):
        super().__init__(name, hp, damage)

        self.mana = mana

        def attack(self):
            print(f'Маг {self.name} заклинает и наносит {self.damage} урона')


warrior = Warrior("Артур", 100, 25, 'Эскалибур ')

mage = Mage('Кайзер', 70, 20, 200)

characters = [warrior, mage]

for character in characters:
    character.info()
    character.attack()
    print('------------')
"""
















class Character:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self):
        print(f'{self.name} наносит {self.damage} урона')    

    def info(self):
        print(f'Имя: {self.name}')
        print(f'Здоровье: {self.hp}')
        print(f'Урон: {self.damage}')


class Uchiha(Character):
    def __init__(self, name, hp, damage, texnica):
        super().__init__(name, hp, damage)
        self.texnica = texnica

    def attack(self):
        print(f'Учиха {self.name} атакует {self.texnica} и наносит {self.damage} урона')


class Naruto(Character):
    def __init__(self, name, hp, damage, rasengan):
        super().__init__(name, hp, damage)
        self.rasengan = rasengan

    def attack(self):
        print(f'Узумаки {self.name} атакует {self.rasengan} и наносит {self.damage} урона')



itachi = Uchiha("Саске", "", 150, 120, 'Сусаном')
naruto = Naruto('Наруто', 170, 200, 'Расенганом')

characters = [itachi, naruto]

for character in characters:
    character.info()
    character.attack()
    print('----------------------')