import matplotlib.pyplot as plt


def plot_function(x_vector, y_vector, function_name):
    """
    Построение графика по векторам X, Y

    Args:
        x_vector: вектор значений X
        y_vector: вектор значений Y
        function_name: название функции для заголовка
    """
    plt.figure(figsize=(10, 6))
    plt.plot(x_vector, y_vector, 'b-', linewidth=2, label=function_name)
    plt.title(f'График функции: {function_name}', fontsize=14)
    plt.xlabel('X', fontsize=12)
    plt.ylabel('Y', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def print_xy_table(x_vector, y_vector, decimals=3):
    """
    Вывод таблицы X Y в две строчки с учетом разрядности чисел

    Args:
        x_vector: вектор значений X
        y_vector: вектор значений Y
            decimals: количество знаков после запятой
        """
    print("\nТаблица значений X и Y:")
    print("X: ", end="")
    for x in x_vector:
        print(f"{x:.{decimals}f}".rjust(decimals + 5), end=" ")

    print("\nY: ", end="")
    for y in y_vector:
        print(f"{y:.{decimals}f}".rjust(decimals + 5), end=" ")
    print("\n")