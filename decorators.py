from fontTools.misc.cython import returns
import time

# декоратор для отметки начала и завершения работы функции
def timer_decorator(func):
    """Декоратор для измерения времени выполнения функции"""
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функция {func.__name__} выполнилась за {end_time - start_time:.6f} секунд")
        return result
    return wrapper



# декоратор для проверки нужного типа данных
def type_check(*expected_types):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # проверяем числовые аргументы
            for arg, expected_type in zip(args, expected_types):
                if not isinstance(arg, expected_type):
                    raise TypeError(f"Expected {expected_type.__name__}, got {type(arg).__name__}")
            # проверяем именнованные аргументы
            for key, value in kwargs.items():
                if key in func.__annotations__:
                    expected_type = func.__annotations__[key]
                    if not isinstance(value, expected_type):
                        raise TypeError(f"Expected {expected_type.__name__} for {key}, got {type(value).__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator


# декоратор для ограничения величины значений
def validate_range_decorator(min_val=-1000, max_val=1000):
    def decorator(func):
        def wrapper(x):
            # проверка, входит ли число в заданный диапазон
            if not (min_val <= x <= max_val):
                raise ValueError(f"Аргумент {x} вне допустимого диапазона [{min_val}, {max_val}]")
            return func(x)
        return wrapper
    return decorator

