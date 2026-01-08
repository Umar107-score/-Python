fruits = ['apple', 'banana', 'mango']

print(fruits)

for fruit in fruits:
    print(f'i like {fruit}')

#for - канча жолу кайталарын билсен

count = 0
while count < 3:
    print('Hello')
    count += 1
    
# while - шарт туура болсо иштей берет

def say_hello():
    print("Привет ")

for i in range(0, 100 + 1):
    if i == 99: 
        continue
    print(i)

for i in range(0, 10 + 1):
    if i == 99: 
        break
    print(i)
