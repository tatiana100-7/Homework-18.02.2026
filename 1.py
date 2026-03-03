"""
Задание: Напишите функцию arithmetic_operation(operation), которая принимает
символ одной из четырех арифметических операций, а возвращает функцию
двух аргументов для соответствующей операции.
"""

def arithmetic_operation(operation):
    if operation == '+':
        def add(x, y):
            return x + y

        return add

    elif operation == '-':
        def subtract(x, y):
            return x - y

        return subtract

    elif operation == '*':
        def multiply(x, y):
            return x * y

        return multiply

    elif operation == '/':
        def divide(x, y):
            return x / y

        return divide

    else:
        print("Ошибка: допустимы только операции +, -, *, /")
        return None


print("=" * 50)
print("ЗАДАЧА 1: arithmetic_operation")
print("=" * 50)


plus = arithmetic_operation('+')  # plus теперь умеет складывать
minus = arithmetic_operation('-')  # minus теперь умеет вычитать
multiply = arithmetic_operation('*')  # multiply теперь умеет умножать
divide = arithmetic_operation('/')  # divide теперь умеет делить

# Проверяем работу каждой функции
print("Сложение: 15 + 7 =", plus(15, 7))  # 22
print("Вычитание: 20 - 8 =", minus(20, 8))  # 12
print("Умножение: 6 * 9 =", multiply(6, 9))  # 54
print("Деление: 45 / 5 =", divide(45, 5))  # 9.0

# Дополнительные примеры
print("\nДополнительные примеры:")
print("100 + 250 =", plus(100, 250))  # 350
print("1000 - 350 =", minus(1000, 350))  # 650
print("12 * 12 =", multiply(12, 12))  # 144
print("144 / 12 =", divide(144, 12))  # 12.0

















