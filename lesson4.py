# if - эсли(эгерде)
# elif = еще(дагы)
# else = иначе

# age = -1

# if age <= 0:
#     print('ты еще не родился')

# elif age >=18:
#     print('Совершеннолетний')    

# else:
#     print('Не совершеннолетний')




"""
gin = int(input('Введите погоду:'))

if gin > 30:
    print('Жарко')

elif gin  > 20:
    print('Тепло')

elif gin > 10:
    print('Прохладно')

else:
    print('Че за лединка')
"""
"""
login = "Umar"
passw = '123456789'

username  = input("Введите имя пользователя: ")
password  = input("Введите пароль: ")

if username == login and password == passw:
    print('welcome')
else:
    ('not welcome')


   """


san1 = int(input('введите первую цифру: '))
san2 = int(input('введите вторую цифру: '))

operation = input('Введите операцию (+, -, /, * ): ')

if operation == "+":
    print(san1 + san2)

elif operation == "-":
    print(san1 - san2)

elif operation == "/":
    print(san1 / san2)

elif operation == "*":
    print(san1 * san2)
else:
    print("Неверно")