# Основна функція, що робить заміни у матриці (Якщо к-сть елементів, які 0> парна, то -> замінюємо половину на 0, інакше — заміна всіх 0> елеменитів на їх кількість)
def solutionMatrix(matrix):
    countNegative = countNeg(matrix)
    # Якщо 0 від’ємних, то повертаємо без замін
    if countNegative == 0:
        return matrix
    # Якщо парна кількість, то заміна лише половини на 0
    if countNegative % 2 == 0:
        to_replace = countNegative // 2
        replaced = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] < 0 and replaced < to_replace:
                    matrix[i][j] = 0
                    replaced += 1
    else:
        # непарна кількість — замінюємо всі на кількість
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] < 0:
                    matrix[i][j] = countNegative

    return matrix

# Прорахунок кількості від’ємних елементів
def countNeg(matrix):
    count = 0
    for row in matrix:
        for el in row:
            if el < 0:
                count += 1
    return count

# Вивід нашої матриці у зручному вигляді
def paintMatrix(matrix):
    for row in matrix:
        print(row)

def main():
    # Матриці для показу всіх можливих результатів (Міняєте назву матриці знизу, я комент додам де саме на необхідну)
    matrix1 = [ # Всі додатні
        [1, 2, 3, 4, 5, 6],
        [7, 8, 9, 10, 11, 12],
        [13, 14, 15, 16, 17, 18],
        [19, 20, 21, 22, 23, 24],
        [25, 26, 27, 28, 29, 30]
    ]

    matrix2 = [ # Парна кількість від’ємних
        [1, -2, 3, -4, 5, 6],
        [-7, 8, 9, -10, 11, 12],
        [13, 14, -15, 16, 17, -18],
        [19, 20, 21, -22, 23, 24],
        [-25, 26, 27, 28, 29, 30]
    ]

    matrix3 = [ # Неперна кількість від’ємних
        [1, -2, 3, -4, 5, 6],
        [-7, 8, 9, -10, 11, 12],
        [13, 14, -15, 16, 17, -18],
        [19, 20, 21, 22, 23, 24],
        [-25, 26, 27, 28, 29, 30]
    ]

    print("Початкова матриця:")
    paintMatrix(matrix3) # Тут назву мінять

    result = solutionMatrix(matrix3) # Тут назву мінять

    print("\nОброблена матриця:")
    paintMatrix(result)


main()