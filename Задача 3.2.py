import math

a = float(input("Введіть сторону a: "))
b = float(input("Введіть сторону b: "))
c = float(input("Введіть сторону c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Помилка: сторони повинні бути додатними")
else:
    p = (a + b + c) / 2
    under_root = p * (p - a) * (p - b) * (p - c)

    if under_root <= 0:
        print("Помилка: трикутник з такими сторонами не існує")
    else:
        area = math.sqrt(under_root)
        print(f"Площа трикутника: {area:.4f}")