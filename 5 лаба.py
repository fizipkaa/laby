from random import *

def MakeMatr(n, a, b):
    """ Создание квадратной матрицы NxN случайными
    целыми числами в диапазоне [a, b] """
    Matr = []
    for Row in range(n):
        Matr.append([0] * n)
        for Col in range(n):
            Matr[Row][Col] = randint(a, b)
    return Matr

def PrintMatr(Matr):
    """ Вывод матрицы на экран """
    n = len(Matr)
    for Row in range(n):
        for Col in range(n):
            print("{0:4d}".format(Matr[Row][Col]), end=" ")
        print()
    print()

def FindMaxMin(Matr):
    """ Поиск наибольшего и наименьшего элементов.
    Возвращает кортеж: (максимум, столбец максимума,
    минимум, столбец минимума), столбцы с нуля """
    n = len(Matr)
    vmax = Matr[0][0]
    vmin = Matr[0][0]
    cmax = 0
    cmin = 0
    for Row in range(n):
        for Col in range(n):
            if Matr[Row][Col] > vmax:
                vmax = Matr[Row][Col]
                cmax = Col
            if Matr[Row][Col] < vmin:
                vmin = Matr[Row][Col]
                cmin = Col
    return (vmax, cmax, vmin, cmin)

def SwapCols(Matr, c1, c2):
    """ Обмен местами столбцов c1 и c2.
    Возвращает новую матрицу """
    n = len(Matr)
    NMatr = []
    for Row in range(n):
        NMatr.append(Matr[Row][:])   
    for Row in range(n):
        tmp = NMatr[Row][c1]
        NMatr[Row][c1] = NMatr[Row][c2]
        NMatr[Row][c2] = tmp
    return NMatr

def DiagSum(Matr):
    """ Сумма элементов главной диагонали """
    n = len(Matr)
    s = 0
    for i in range(n):
        s += Matr[i][i]
    return s

n = int(input("Введите размер матрицы (NxN): "))
if n < 2:
    n = 2
A = MakeMatr(n, -10, 10)
print("Исходная матрица:")
PrintMatr(A)
(vmax, cmax, vmin, cmin) = FindMaxMin(A)
print("Наибольший элемент {0} в столбце {1}".format(vmax, cmax + 1))
print("Наименьший элемент {0} в столбце {1}".format(vmin, cmin + 1))
B = SwapCols(A, cmax, cmin)
print("Матрица после обмена столбцов:")
PrintMatr(B)
print("Сумма главной диагонали исходной матрицы: {0}".format(DiagSum(A)))
print("Сумма главной диагонали новой матрицы: {0}".format(DiagSum(B)))
