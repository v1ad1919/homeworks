while True:
    days = int(input('введите колличество учебных дней'))
    if days>0 and days<=7:
        break
    else:
        print("ошибка")
count=1
vsego=0
while count <= days:
    chas = int(input(f'введите колличество часов работы в {count} день'))
    if chas<0 or chas>24:
        print("ошибка")
        break
    count +=1
    vsego+=chas
print(f'на учебу было потрачено {vsego} часов в неделю')




