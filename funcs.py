import math
from decorators import *

# задаю линейную функцию

@timer_decorator
def linear(x):
    return 2 * x - 3

# задаю квадратичную функцию
@timer_decorator
@type_check(int)
def quadr(x):
    return x ** 2 - 7

# задаю кубическую функцию
@timer_decorator
@type_check(int)
def cubef(x):
    return x ** 3 + 12

# задаю функцию синуса

@validate_range_decorator
@timer_decorator
def sinusoid(x):
    return 2 * math.sin(x) + 3

# задаю логарифмическую функцию
@timer_decorator
@validate_range_decorator(0, 10000)
def logarifm(x):
    return math.log(x, 4)


# Словарь доступных функций для удобного выбора
available_functions = {
    '1': ('Линейная функция (y=2x-3)', linear),
    '2': ('Квадратичная функция (y=x^2-7)', quadr),
    '3': ('Кубическая функция (y=x^3+12)', cubef),
    '4': ('Функция синуса (y=2*sin(x)+3)', sinusoid),
    '5': ('Логарифмическая функция (y=log(x, 4)', logarifm),

}