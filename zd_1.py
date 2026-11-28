#Я не заметил что у заданий есть свои названия,не знаю ка удалить первый вариант :)
def ploshchad(r):
    pi = 3.14
    return pi * r**2
def dlina(r):
    pi = 3.14
    return 2 * pi * r
r = float(input("Радиус: "))
print("Площадь:", ploshchad(r))
print("Длина:", dlina(r))
