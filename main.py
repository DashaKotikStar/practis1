import random

print("=" * 60)
print("ПРАКТИКА 1 — РЕШЕНИЕ ЗАДАНИЙ")
print("=" * 60)

print("\n" + "=" * 60)
print("ЗАДАНИЕ 1: ")
print("=" * 60)

N = 20
lst = [random.randint(-10, 10) for _ in range(N)]

print(f"\nНачальный список ({len(lst)} элементов):")
print(lst)

mid = N // 2

# --- Сортируем левую половину по возрастанию (пузырьком) ---
print(f"\nСортируем левую половину (индексы 0–{mid-1}) по возрастанию...")
for i in range(mid):
    for j in range(mid - 1 - i):
        if lst[j] > lst[j + 1]:
            lst[j], lst[j + 1] = lst[j + 1], lst[j]

# --- Сортируем правую половину по убыванию (пузырьком) ---
print(f"Сортируем правую половину (индексы {mid}–{N-1}) по убыванию...")
for i in range(mid, N):
    for j in range(i + 1, N):
        if lst[i] < lst[j]:  # если текущий меньше следующего — меняем
            lst[i], lst[j] = lst[j], lst[i]

print(f"\nОтсортированный список:")
print(lst)

import random

print("\n" + "=" * 60)
print("ЗАДАНИЕ 2: перебрасываются в другую сторону")
print("=" * 60)

N = 45
lst = [random.randint(-20, 20) for _ in range(N)]

print(f"\nНачальный список ({len(lst)} элементов):")
print(lst)

# --- Находим min и max вручную ---
min_val = lst[0]
max_val = lst[0]
for num in lst:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num

third = N // 3  # 15

print(f"\nМинимум списка: {min_val}")
print(f"Максимум списка: {max_val}")

# --- Собираем ВСЕ чётные из 1/3 и 3/3 ---
evens = []
odds = []

# Берём элементы из первой и третьей трети
for i in range(third):                     # 1/3
    if lst[i] % 2 == 0:
        evens.append(lst[i])
    else:
        odds.append(lst[i])

for i in range(2 * third, N):             # 3/3
    if lst[i] % 2 == 0:
        evens.append(lst[i])
    else:
        odds.append(lst[i])

# --- Дополняем до 15, если не хватает (на случай дисбаланса) ---
while len(evens) < third:
    evens.append(0)  # добавляем чётное число (0 — чётное)
while len(odds) < third:
    odds.append(1)   # добавляем нечётное число (1 — нечётное)

# Обрезаем, если вдруг больше 15 (маловероятно, но для надёжности)
evens = evens[:third]
odds = odds[:third]

# --- Сортируем чётные (для 1/3) пузырьком по возрастанию ---
for i in range(third):
    for j in range(third - 1 - i):
        if evens[j] > evens[j + 1]:
            evens[j], evens[j + 1] = evens[j + 1], evens[j]

# --- Сортируем нечётные (для 3/3) пузырьком по возрастанию ---
for i in range(third):
    for j in range(third - 1 - i):
        if odds[j] > odds[j + 1]:
            odds[j], odds[j + 1] = odds[j + 1], odds[j]

# --- Формируем вторую треть: чередуем max и min ---
middle_part = []
for i in range(third):
    if i % 2 == 0:
        middle_part.append(max_val)
    else:
        middle_part.append(min_val)

# --- Собираем итоговый список ---
lst = evens + middle_part + odds

print(f"\nИтоговый список:")
print(lst)






print("\n" + "=" * 60)
print("ЗАДАНИЕ 2: заменяются на 0 или 1")
print("=" * 60)

N = 45
original_list = [random.randint(-20, 20) for _ in range(N)]
print(f"\nНачальный список ({len(original_list)} элементов):")
print(original_list)

# Находим min и max вручную
min_val = original_list[0]
max_val = original_list[0]
for num in original_list:
    if num < min_val:
        min_val = num
    if num > max_val:
        max_val = num

third = N // 3  # 15

print(f"\nМинимум списка: {min_val}")
print(f"Максимум списка: {max_val}")

# --- Часть 1: первая треть — ТОЛЬКО чётные числа из всей первой трети, отсортированные ---
part1 = original_list[:third]
even_nums = []
for num in part1:
    if num % 2 == 0:
        even_nums.append(num)

# Дополняем до 15 элементов, если не хватает (например, нулями или последним чётным)
while len(even_nums) < third:
    even_nums.append(0)  # или even_nums.append(even_nums[-1]) если не пусто
even_nums = even_nums[:third]  # обрезаем, если больше

# Сортируем чётные пузырьком
for i in range(len(even_nums)):
    for j in range(len(even_nums) - 1 - i):
        if even_nums[j] > even_nums[j + 1]:
            even_nums[j], even_nums[j + 1] = even_nums[j + 1], even_nums[j]

# --- Часть 2: вторая треть — чередуем max и min ---
part2 = []
for i in range(third):
    if i % 2 == 0:
        part2.append(max_val)
    else:
        part2.append(min_val)

# --- Часть 3: третья треть — ТОЛЬКО нечётные числа из всей третьей трети, отсортированные ---
part3 = original_list[2*third:]
odd_nums = []
for num in part3:
    if num % 2 != 0:  # нечётное
        odd_nums.append(num)

# Дополняем до 15, если не хватает
while len(odd_nums) < third:
    odd_nums.append(1)  # или любое нечётное
odd_nums = odd_nums[:third]

# Сортируем нечётные пузырьком
for i in range(len(odd_nums)):
    for j in range(len(odd_nums) - 1 - i):
        if odd_nums[j] > odd_nums[j + 1]:
            odd_nums[j], odd_nums[j + 1] = odd_nums[j + 1], odd_nums[j]

# Собираем итоговый список
result = even_nums + part2 + odd_nums

print(f"\nИтоговый список:")
print(result)
