"""
class Group:
    def_init_(self, name, count,):
    self.name = name
    self.count = count 

    def main(self):
        print(f'Новая группа {self.name}, количества студентов {self.count}')



a = Group('Group 93', 6)
print(a.main())

"""









"""

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year


    def info(self):
        print(f'Бренд: {self.brand}, Модель: {self.model}, Год выпуска: {self.year}')


bmw = Car("BMW", "M5 F90", 2022)        
bmw.info()

mercedes = Car("Mercedes","CLS 63",2023)
mercedes.info()

"""




"""
class Phone:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year


    def start_the_phone(self):
        print(f'Телефон {self.brand} {self.model} запущен.')

    def stop_the_phone(self):
        print(f'Телефон {self.brand} {self.model}  остоновлен.')


class Phone (Phone):

    def charge(self):
        print(f'Телефон {self.brand} {self.model} запущен')


phone = Phone ("Iphone", "16", 2024)        
phone.start_the_phone()
phone.stop_the_phone()

phone_phone = Phone("Samsung", "S 26", 2025)
phone.start_the_phone()
phone_phone.stop_the_phone()
phone_phone.charge()
"""















"""

class User:
    def __init__(self, name, age, balance):
        self.name = name
        self.__age = age
        self.__balance = balance


    def set_age(self, new_age, new_balance, new_name):
        if new_age < 0:
            print('Возраст не может быть отрицательным')
        else:
            self.__age = new_age, self.__balance = new_balance, self.name = new_name

    def get_info(self):
        print(f'Имя: {self.name}, Возраст: {self.__age}, Баланс: {self.__balance}')

user = User('Askat', 18, 200)

print('Старые данные')
print(user.get_info())

new_age = -1
new_balance = 300
new_name = "Umar"
user.set.name(new_name)
user.set_balance(new_balance)
user.set_age(new_age)
print('Новые Данные')
print(user.get_info())
"""










































"""

f = input("Напишитье свои данные: ")


class User:
    def init(self, name, age, balance):
        self.name = name
        self._age = age
        self._balance = balance


    def set_age(self, new_age):
        if new_age < 0:
            print('Возраст не может быть отрицательным')
        else:
            self._age = new_age

    def set_balance(self, new_balance):
        if new_balance < 0:
         print('Балансе не может быть отрицательным')
        else:
            self._balance = new_balance

    def get_info(self):
       print(f'Имя: {self.name}, Возраст: {self.age}, Баланс: {self.balance}')
if f == 'Умар 12, 5000' :
    print("Старые данные и Новые Данные")



user = User = ('Умар', 11, 500)

print('Старые данные')
print(User.get_info())

new_age = 12
new_balance = 5000
user.set_age(new_age)
user.set_balance(new_balance)
print('Новые Данные')
print(user.info_get())

"""




# Умар, 11, 5000












class User:
    def __init__(self, name, age, balance):
        self.__name = name
        self.__age = age
        self.__balance = balance

    def set_name(self, new_name):
        if new_name == "":
            print('Имя не может быть пустым')
        else:
            self.__name = new_name

    def set_age(self, new_age):
        if new_age <= 0:
            print('Возраст не может быть отрицательным или равен нулю')
        else:
            self.__age = new_age

    def set_balance(self, new_balance):
        if new_balance < 0:
            print('Недостаточно средств, пополните баланс')
        else:
            self.__balance = new_balance

    def get_info(self):
        print(f'Имя: {self.__name}, Возраст: {self.__age}, Баланс: {self.__balance}')


name = input('Введите имя: ')
age = int(input('Введите возраст: '))
balance = int(input('Введите баланс: '))

user = User(name, age, balance)

print('Старые данные')
user.get_info()

new_name = input('Введите новое имя: ')
new_age = int(input('Введите новый возраст: '))
new_balance = int(input('Введите новый баланс: '))

user.set_name(new_name)
user.set_age(new_age)
user.set_balance(new_balance)

print('Новые данные')
user.get_info()
