import random

#randint()
print(random.randint(10,25))

#choice list
colors =["Green","red","Blue"]
print(random.choice(colors))

#shuffle(list)
num =[1,2,3,4,5]
random.shuffle(num) #shuffle list in place
print(num)
