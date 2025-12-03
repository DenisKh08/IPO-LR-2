import math

x = int(input("введите значение x - "))
y = int(input("введите значение y - "))
z = int(input("введите значение z - "))

x = math.pi / 3  
y = math.pi / 6  
z = 2           

part1_base = math.fabs(math.cos(x) - math.cos(y))
part1_exponent = 1 + 2 * (math.sin(y)**2)
part1 = part1_base**part1_exponent

part2 = 1 + z + (z**2)/2 + (z**3)/3 + (z**4)/4

w = part1 * part2

print(f"Значение w = {w}")