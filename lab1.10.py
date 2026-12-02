from datetime import datetime
from time import strftime

value=int(input(f"Введите цену:"))
birthday=input(f"Введите дату рождения:**.**.****:").split('.')
today=datetime.now()
year=int(today.strftime("%Y"))
month=int(today.strftime("%m"))
day=int(today.strftime("%d"))
if int(birthday[2])>year or int(birthday[2])<1900:
    print(f"Ошибка:неправильгный год рождения")
else:
    vip = input(f"VIP?(да/нет):")
    is_vip=vip.lower()=="да"
    age = year - int(birthday[2])
    discount = 0.0
    if age >= 63:
        discount += 0.05
    if value >= 1000:
        discount += 0.1
    if month == int(birthday[1]) and day == int(birthday[0]):
        discount += 0.05
    if is_vip and discount>0.15:
        discount = max(discount,0.15)
    print(f"Итоговая цена:{value - discount * value:.2f}")
    print(f"Итоговая скидка:{discount*100}%")