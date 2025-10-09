import random
a=random.randint(1,3)
while True:
    b=int(input('1=камень, 2=ножницы, 3=бумага запишите число:'))
    if b==a:
        print('ничья')
    if a==3 and b==2:
        print('победа')
    if a==1 and b==3:
        print('победа')
    if a==2 and b==1:
        print('победа')
    if a == 2 and b == 3:
        print('поражение')
    if a == 3 and b == 1:
        print('поражение')
    if a == 1 and b == 2:
        print('поражение')
    break