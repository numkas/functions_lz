def to_seconds(hours, minutes, seconds):
    return hours * 3600 + minutes * 60 + seconds
h = int(input("Часы: "))
m = int(input("Минуты: "))
s = int(input("Секунды: "))
print("Всего секунд:", to_seconds(h, m, s))
