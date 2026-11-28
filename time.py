def to_seconds(hours, minutes, seconds):#Функция для перевода в секунды
    return hours * 3600 + minutes * 60 + seconds#Возвращаем перевод в секунды
h = int(input("Часы: "))#Ввод часов
m = int(input("Минуты: "))#Ввод минут
s = int(input("Секунды: "))#Ввод секунд
print("Всего секунд:", to_seconds(h, m, s))#Вывод общего чсила секунд
