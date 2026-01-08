# type  чтобы узнать тип данных
#1
fruit = "Яблоко"

print(fruit.upper())


txt = "banana"

x = txt.center(100)
#1
#2
print(x)

txt = "Hello, welcome to my world."

t = txt.index("welcome")

print(t)
#2
#3
txt = "3456"

x = txt.isalnum()

print(x)
#3
#4
myTuple = ("John", "Peter", "Vicky")

x = "#".join(myTuple)

print(x)
#4
#5
txt = "50"

x = txt.zfill(10)

print(x)
#5
#6
txt = "Mi casa, su casa."

x = txt.rindex("casa")

print(x)
#6

txt = "Python — эң мыкты программалоо тили"

print(txt[::-1])

txt = "Python — эң мыкты программалоо тили"

print(txt[12:17])

sentence3 = "Python үйрөнүү — бул кызыктуу!"

print(sentence3.upper())
print(sentence3.lower())

txt = "Python — эң мыкты программалоо тили"
print(txt[0])
print(txt[-1])