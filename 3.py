"""
Задание: Напишите программу, которая подсчитает и выведет сумму квадратов
всех двузначных чисел, делящихся на 9. При решении задачи используйте
комбинацию функций filter, map, sum.
"""

print("=" * 60)
print("Сумма квадратов двузначных чисел, кратных 9")
print("=" * 60)

print("\nШАГ 1: Все двузначные числа")
print("-" * 40)

all_numbers = list(range(10, 100))
print(f"Все двузначные числа от 10 до 99:")
print(all_numbers)
print(f"Всего чисел: {len(all_numbers)}")

print("\nШАГ 2: Фильтруем числа, кратные 9")
print("-" * 40)
print("Используем filter(lambda x: x % 9 == 0, all_numbers)")

divisible_by_9 = filter(lambda x: x % 9 == 0, all_numbers)

divisible_by_9_list = list(divisible_by_9)
print(f"Числа, которые делятся на 9:")
print(divisible_by_9_list)
print(f"Таких чисел: {len(divisible_by_9_list)}")

print("\nШАГ 3: Возводим числа в квадрат")
print("-" * 40)
print("Используем map(lambda x: x ** 2, divisible_by_9)")

divisible_by_9 = filter(lambda x: x % 9 == 0, all_numbers)

squares = map(lambda x: x ** 2, divisible_by_9)

squares_list = list(squares)
print(f"Квадраты этих чисел:")
for i in range(len(divisible_by_9_list)):
    print(f"{divisible_by_9_list[i]}² = {squares_list[i]}")
print(f"Все квадраты: {squares_list}")

print("\nШАГ 4: Складываем все квадраты")
print("-" * 40)
print("Используем sum(squares)")

divisible_by_9 = filter(lambda x: x % 9 == 0, all_numbers)
squares = map(lambda x: x ** 2, divisible_by_9)
total_sum = sum(squares)

print(f"Сумма всех квадратов = {total_sum}")



