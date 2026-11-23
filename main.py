import numpy as np

def input_array_size():
    while True:
        try:
            cols = int(input("Введите количество элементов по ширине (столбцов): "))
            rows = int(input("Введите количество элементов по высоте (строк): "))
            if rows > 0 and cols > 0:
                print(f"Установлен размер массива: {rows}x{cols} (высота x ширина).")
                return rows, cols
            else:
                print("Ошибка: размеры должны быть положительными целыми числами.")
        except ValueError:
            print("Ошибка: введите целые числа.")

def create_array_menu(rows, cols):
    if rows <= 0 or cols <= 0:
        print("Ошибка: сначала задайте размер массива (пункт 1 главного меню).")
        return None

    while True:
        print("\n--- СОЗДАНИЕ МАССИВА ---")
        print("1. Вручную")
        print("2. Автоматически (случайные числа от 0 до 100)")
        print("3. Назад")

        sub_choice = input("Выберите вариант: ")

        if sub_choice == "1":
            arr = np.zeros((rows, cols), dtype=int)
            print("Введите элементы массива:")
            for i in range(rows):
                for j in range(cols):
                    while True:
                        try:
                            val = int(input(f"Элемент [{i}][{j}]: "))
                            arr[i, j] = val
                            break
                        except ValueError:
                            print("Ошибка: введите целое число.")
            print("Массив успешно создан вручную!")
            return arr

        elif sub_choice == "2":
            arr = np.random.randint(0, 101, size=(rows, cols))
            print("Массив успешно заполнен случайными числами от 0 до 100!")
            return arr

        elif sub_choice == "3":
            return None
        else:
            print("Ошибка: введите число от 1 до 3.")

def view_array(matrix, title="ТЕКУЩИЙ МАССИВ"):
    if matrix is None:
        print("Ошибка: массив еще не создан (выполните пункты 1 и 2).")
        return

    print(f"\n--- {title} ---")
    for row in matrix:
        # Форматируем вывод: если числа дробные (после деления в задаче 14) - 2 знака после запятой
        if np.issubdtype(matrix.dtype, np.floating):
            print("  ".join(f"{val:7.2f}" for val in row))
        else:
            print("  ".join(f"{val:5d}" for val in row))

def task_14(matrix):
    max_abs = np.max(np.abs(matrix))
    if max_abs == 0:
        print("Ошибка: все элементы массива равны 0, деление невозможно.")
        return
    new_matrix = matrix / max_abs
    print(f"\nНаибольший по модулю элемент: {max_abs}")
    view_array(new_matrix, "РЕЗУЛЬТАТ ЗАДАНИЯ 14 (ДЕЛЕНИЕ НА МАКС. ПО МОДУЛЮ)")

def task_17(matrix):
    # axis=0 сортирует каждый столбец по возрастанию сверху вниз, не меняя исходную матрицу
    sorted_matrix = np.sort(matrix, axis=0)
    view_array(sorted_matrix, "РЕЗУЛЬТАТ ЗАДАНИЯ 17 (СТОЛБЦЫ ПО ВОЗРАСТАНИЮ)")

def task_18(matrix):
    # Копируем массив, чтобы не изменять исходный для других задач
    swapped = matrix.copy()
    swapped[[0, -1]] = swapped[[-1, 0]]
    view_array(swapped, "РЕЗУЛЬТАТ ЗАДАНИЯ 18 (ОБМЕН 1-Й И ПОСЛЕДНЕЙ СТРОКИ)")

def task_21(matrix):
    # Считаем сумму по каждому столбцу (axis=0)
    col_sums = np.sum(matrix, axis=0)
    max_col_idx = int(np.argmax(col_sums))
    max_sum = col_sums[max_col_idx]
    print("\n--- РЕЗУЛЬТАТ ЗАДАНИЯ 21 ---")
    print(f"Суммы по столбцам: {col_sums}")
    print(f"Столбец с наибольшей суммой: № {max_col_idx + 1} (индекс [{max_col_idx}]), сумма = {max_sum}")

def task_24(matrix):
    # Находим координаты (строка, столбец) максимального элемента матрицы
    max_idx = np.unravel_index(np.argmax(matrix), matrix.shape)
    row_idx, col_idx = int(max_idx[0]), int(max_idx[1])
    max_val = matrix[row_idx, col_idx]
    print("\n--- РЕЗУЛЬТАТ ЗАДАНИЯ 24 ---")
    print(f"Максимальный элемент: {max_val}")
    print(f"Позиция (счет с 1): строка {row_idx + 1}, столбец {col_idx + 1}")
    print(f"Индексы в массиве (счет с 0): [{row_idx}][{col_idx}]")

def functions_menu(matrix):
    if matrix is None:
        print("Ошибка: сначала создайте массив (пункты 1 и 2).")
        return

    while True:
        print("\n--- ВЫПОЛНЕНИЕ ФУНКЦИЙ (Вариант 13) ---")
        print("а. (14) Новый массив путем деления всех элементов на наибольший по модулю")
        print("б. (17) Упорядочить по возрастанию элементы каждого столбца")
        print("в. (18) Поменять местами первую и последнюю строку")
        print("г. (21) Найти столбец с наибольшей суммой элементов")
        print("д. (24) Найти номер строки и столбца максимального элемента")
        print("е. Назад")

        f_choice = input("Выберите пункт (а-е): ").strip().lower()

        if f_choice == "а":
            task_14(matrix)
        elif f_choice == "б":
            task_17(matrix)
        elif f_choice == "в":
            task_18(matrix)
        elif f_choice == "г":
            task_21(matrix)
        elif f_choice == "д":
            task_24(matrix)
        elif f_choice == "е":
            break
        else:
            print("Ошибка: введите букву от 'а' до 'е' (на русской раскладке).")

def main():
    rows = 0
    cols = 0
    matrix = None

    while True:
        print("\n--- ГЛАВНОЕ МЕНЮ ---")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            rows, cols = input_array_size()
            matrix = None
        elif choice == "2":
            new_matrix = create_array_menu(rows, cols)
            if new_matrix is not None:
                matrix = new_matrix
        elif choice == "3":
            view_array(matrix)
        elif choice == "4":
            functions_menu(matrix)
        elif choice == "5":
            print("Завершение работы программы.")
            break
        else:
            print("Ошибка: введите число от 1 до 5.")

if __name__ == "__main__":
    main()
