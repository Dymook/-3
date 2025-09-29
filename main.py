from decorators import *
from funcs import *
from visuality import *
import numpy as np


def calculate_function_values(func, a, b, step):
    """Вычисление значений функции на заданном интервале"""
    x_values = np.arange(a, b + step, step)
    y_values = [func(x) for x in x_values]
    return x_values, y_values


def main():
    print("=" * 60)
    print("ПРОГРАММА ДЛЯ ВЫЧИСЛЕНИЯ И ВИЗУАЛИЗАЦИИ ФУНКЦИЙ")
    print("=" * 60)

    # Вывод доступных функций
    print("\nДоступные функции:")
    for key, (description, _) in available_functions.items():
        print(f"{key}. {description}")

    # Выбор функции
    while True:
        choice = input("\nВыберите номер функции (1-5): ")
        if choice in available_functions:
            function_description, selected_function = available_functions[choice]
            print(f"Выбрана функция: {function_description}")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

    # Ввод параметров
    print("\nВведите параметры для вычисления:")
    while True:
        try:
            a = float(input("Начало интервала (a): "))
            b = float(input("Конец интервала (b): "))
            step = float(input("Шаг вычисления: "))

            if a >= b:
                print("Ошибка: a должно быть меньше b")
                continue
            if step <= 0:
                print("Ошибка: шаг должен быть положительным")
                continue

            break
        except ValueError:
            print("Ошибка: введите числовые значения")

    # Вычисление значений
    try:
        x_vector, y_vector = calculate_function_values(selected_function, a, b, step)

        # Вывод результатов
        print("\n" + "=" * 40)
        print("РЕЗУЛЬТАТЫ ВЫЧИСЛЕНИЙ")
        print("=" * 40)

        # Вывод таблицы
        print_xy_table(x_vector, y_vector)

        # Построение графика
        print("Построение графика...")
        plot_function(x_vector, y_vector, function_description)

        # Дополнительная информация
        print(f"Количество точек: {len(x_vector)}")
        print(f"Минимальное значение Y: {min(y_vector):.3f}")
        print(f"Максимальное значение Y: {max(y_vector):.3f}")

    except Exception as e:
        print(f"Ошибка при вычислениях: {e}")

if main:
    main()


# Некоторые части файлов были созданы с использованием интернета и ии