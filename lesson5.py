#1
fruits = {"apple", "banana", "cherry"}

fruits.add("orange")

print(fruits)
#1
#2
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

z = x.difference(y)

print(z)
#2
#3
x = {"f", "e", "d", "c", "b", "a"}
y = {"a", "b", "c"}

z = x.issuperset(y)

print(z)
#3
#4
fruits = {"apple", "banana", "cherry"}

fruits.discard("banana")

print(fruits)
#4
#5
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

z = x.union(y)

print(z)
#5
#6
fruits = {"apple", "banana", "cherry"}

fruits.pop()

print(fruits)
#6

loterea = {10,100,1000,10000,100000}
print(loterea)
loterea.pop()
loterea.pop()