import math

a = float(input("Введите значение длины основы трапеции a = "))
b = float(input("Введите значение длины основы трапеции b = "))
c = float(input("Введите значение длины основы трапеции c = "))
d = float(input("Введите значение длины основы трапеции d = "))

p = (a + b + c + d) / 2

part1 = a + b / math.fabs(a - b)
part2 = math.sqrt((p - a) * (p - b) * (p - a - c) * (p - a - d))
part3 = part1 * part2

print(part3)