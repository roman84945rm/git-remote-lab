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
            # randint(0, 101) генерирует числа от 0 до 100 включительно
            arr = np.random.randint(0, 101, size=(rows, cols))
            print("Массив успешно заполнен случайными числами от 0 до 100!")
            return arr

        elif sub_choice == "3":
            return None
        else:
            print("Ошибка: введите число от 1 до 3.")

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
            print("Раздел в разработке...")
        elif choice == "4":
            print("Раздел в разработке...")
        elif choice == "5":
            print("Завершение работы программы.")
            break
        else:
            print("Ошибка: введите число от 1 до 5.")

if __name__ == "__main__":
    main()
