EPSILON = 1e-9

count = int(input("Введіть кількість товарів у чеку: "))

items_sum = 0.0
for index in range(1, count + 1):
    items_sum += float(input(f"Введіть вартість товару {index}: "))

receipt_total = float(input("Введіть підсумкову суму з чеку: "))

print(f"Сума товарів: {items_sum:.2f}")
print(f"Сума з чеку: {receipt_total:.2f}")

if abs(items_sum - receipt_total) < EPSILON:
    print("Сума в чеку коректна")
else:
    print("Сума в чеку некоректна")