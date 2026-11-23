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
            print("Раздел в разработке...")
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
