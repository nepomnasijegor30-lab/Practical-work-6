import random


# Вывод массива
def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{x:5}" for x in row))


# Ввод размера массива
def input_size():
    while True:
        try:
            rows = int(input("Введите количество строк: "))
            cols = int(input("Введите количество столбцов: "))

            if rows > 0 and cols > 0:
                return rows, cols

            print("Размеры должны быть положительными!")

        except ValueError:
            print("Введите целые числа!")


# Создание массива вручную
def create_manual(rows, cols):
    matrix = []

    for i in range(rows):
        row = []

        for j in range(cols):
            while True:
                try:
                    value = int(input(
                        f"Введите элемент [{i}][{j}]: "
                    ))
                    row.append(value)
                    break
                except ValueError:
                    print("Введите целое число!")

        matrix.append(row)

    return matrix


# Создание случайного массива
def create_random(rows, cols):
    return [
        [random.randint(0, 100) for j in range(cols)]
        for i in range(rows)
    ]


# Функция 7. Главная и побочная диагонали
def task_7(matrix):
    if not matrix:
        print('Матрица пустая')
        return
    rows = len(matrix)
    cols = len(matrix[0])

    print("Главная диагональ:")

    for i in range(min(rows, cols)):
        print(matrix[i][i], end=" ")

    print("\nПобочная диагональ:")

    for i in range(min(rows, cols)):
        print(matrix[i][cols - 1 - i], end=" ")

    print()


# Функция 15. Вычитание последней строки
def task_15(matrix):
    if not matrix or len(matrix) < 2:
        print("Для выполнения задания нужно минимум 2 строки.")
        return matrix

    if any(len(row) != len(matrix[-1]) for row in matrix):
        print("Все строки должны иметь одинаковое количество элементов.")
        return matrix
    result = [row[:] for row in matrix]
    last_row = matrix[-1]

    for i in range(len(matrix) - 1):
        for j in range(len(matrix[i])):
            result[i][j] -= last_row[j]

    return result


# Функция 17. Сортировка каждого столбца
def task_17(matrix):
    if not matrix or not matrix[0]:
        print("Матрица пустая!")
        return matrix

    if any(len(row) != len(matrix[0]) for row in matrix):
        print("Строки матрицы должны иметь одинаковую длину.")
        return matrix
    result = [row[:] for row in matrix]
    rows = len(result)
    cols = len(result[0])

    for j in range(cols):
        column = sorted(result[i][j] for i in range(rows))

        for i in range(rows):
            result[i][j] = column[i]

    return result


# Функция 27. Удаление столбца с максимальным элементом
def task_27(matrix):
    if not matrix or not matrix[0]:
        print("Матрица пустая!")
        return matrix

    if any(len(row) != len(matrix[0]) for row in matrix):
        print("Строки матрицы должны иметь одинаковую длину.")
        return matrix
    max_value = max(max(row) for row in matrix)

    for i in range(len(matrix)):
        if max_value in matrix[i]:
            column = matrix[i].index(max_value)
            break

    result = []

    for row in matrix:
        new_row = row[:column] + row[column + 1:]
        result.append(new_row)

    return result


# Функция 29. Замена элементов суммой первой строки
def task_29(matrix):
    if not matrix or not matrix[0]:
        print("Матрица пустая!")
        return matrix

    if any(len(row) != len(matrix[0]) for row in matrix):
        print("Строки матрицы должны иметь одинаковую длину.")
        return matrix
    result = [row[:] for row in matrix]
    total = sum(matrix[0])

    for i in range(len(result)):
        for j in range(len(result[i])):
            if result[i][j] < total:
                result[i][j] = total

    return result

# Информация о массиве
def show_matrix_info(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    print("Количество строк:", rows)
    print("Количество столбцов:", cols)
    print("Всего элементов:", rows * cols)

# Меню функций
def functions_menu(matrix):
    while True:
        print("\n===== ВЫПОЛНЕНИЕ ФУНКЦИЙ =====")
        print("a. Главная и побочная диагонали")
        print("b. Вычитание последней строки")
        print("c. Сортировка столбцов")
        print("d. Удаление столбца с максимальным элементом")
        print("e. Замена элементов суммой первой строки")
        print("f. Информация о массиве")
        print("0. Назад")

        choice = input("Выберите функцию: ").lower()

        if choice == "a":
            task_7(matrix)

        elif choice == "b":
            matrix = task_15(matrix)
            print("Результат:")
            print_matrix(matrix)

        elif choice == "c":
            matrix = task_17(matrix)
            print("Результат:")
            print_matrix(matrix)

        elif choice == "d":
            matrix = task_27(matrix)
            print("Результат:")
            print_matrix(matrix)

        elif choice == "e":
            matrix = task_29(matrix)
            print("Результат:")
            print_matrix(matrix)

        elif choice == "f":
            show_matrix_info(matrix)

        elif choice == "0":
            return matrix

        else:
            print("Неверный пункт меню!")
            # Главное меню
def main():
    matrix = None

    while True:
        print("\n========== ГЛАВНОЕ МЕНЮ ==========")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            rows, cols = input_size()
            matrix = None
            print("Размер массива сохранен!")

        elif choice == "2":
            if "rows" not in locals():
                print("Сначала задайте размер массива!")
                continue

            print("1. Создать вручную")
            print("2. Создать автоматически")
            print("0. Назад")

            method = input("Выберите способ: ")

            if method == "1":
                matrix = create_manual(rows, cols)

            elif method == "2":
                matrix = create_random(rows, cols)

            elif method == "0":
                continue

            else:
                print("Неверный выбор!")
                continue

            print("Массив успешно создан!")

        elif choice == "3":
            if matrix is None:
                print("Сначала создайте массив!")
            else:
                print("Ваш массив:")
                print_matrix(matrix)

        elif choice == "4":
            if matrix is None:
                print("Сначала создайте массив!")
            else:
                matrix = functions_menu(matrix)

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Неверный пункт меню!")


if __name__ == "__main__":
    main()