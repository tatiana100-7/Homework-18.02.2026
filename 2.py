"""
Задание: Напишите свою функцию simple_map(transformation, values),
которая из одного списка делает другой. Каждый элемент результирующего
списка должен получаться применением функции преобразования transformation
к соответствующему элементу списка values.
"""


def simple_map(transformation, values):
    result = []

    for item in values:
        transformed_item = transformation(item)
        result.append(transformed_item)

    return result

print("=" * 50)
print("ЗАДАЧА 2: simple_map")
print("=" * 50)


numbers = [1, 2, 3, 4, 5, 6]
print("Исходный список:", numbers)

def double(x):
    return x * 2

result1 = simple_map(double, numbers)
print("После умножения на 2:", result1)

def square(x):
    return x ** 2

result2 = simple_map(square, numbers)
print("После возведения в квадрат:", result2)

def add_ten(x):
    return x + 10

result3 = simple_map(add_ten, numbers)
print("После прибавления 10:", result3)

def is_even(x):
    return x % 2 == 0

result4 = simple_map(is_even, numbers)
print("Проверка на четность:", result4)

words = ["яблоко", "груша", "банан"]
print("\nРабота со строками:")
print("Исходные слова:", words)

def get_length(word):
    return len(word)


result5 = simple_map(get_length, words)
print("Длины слов:", result5)

def to_upper(word):
    return word.upper()

result6 = simple_map(to_upper, words)
print("Заглавными буквами:", result6)