import os

def FindMaxMin(Matr):
    """ Столбцы наибольшего и наименьшего элементов """
    n = len(Matr)
    rmax, cmax, rmin, cmin = 0, 0, 0, 0
    for Row in range(n):
        for Col in range(n):
            if Matr[Row][Col] > Matr[rmax][cmax]:
                rmax, cmax = Row, Col
            if Matr[Row][Col] < Matr[rmin][cmin]:
                rmin, cmin = Row, Col
    return (cmax, cmin)

def SwapCols(Matr, c1, c2):
    """ Новая матрица с переставленными столбцами """
    NMatr = []
    for Row in Matr:
        NRow = Row[:]
        NRow[c1], NRow[c2] = NRow[c2], NRow[c1]
        NMatr.append(NRow)
    return NMatr

def DiagSum(Matr):
    """ Сумма главной диагонали """
    s = 0
    for i in range(len(Matr)):
        s += Matr[i][i]
    return s

def PrintMatr(Matr, fo):
    """ Вывод матрицы в файл """
    for Row in Matr:
        for x in Row:
            fo.write("{0:5d}".format(x))
        fo.write("\n")

folder = os.path.dirname(os.path.abspath(__file__))
A = []
fi = open(os.path.join(folder, "6 лаба 3 in.txt"), "rt", encoding="utf-8")
for line in fi:
    if line.strip() != "":
        Row = []
        for s in line.split():
            Row.append(int(s))
        A.append(Row)
fi.close()

square = len(A) > 0
for Row in A:
    if len(Row) != len(A):
        square = False

fo = open(os.path.join(folder, "6 лаба 3 out.txt"), "wt", encoding="utf-8")
if not square:
    fo.write("Матрица должна быть квадратной\n")
else:
    (cmax, cmin) = FindMaxMin(A)
    B = SwapCols(A, cmax, cmin)
    fo.write("Исходная матрица:\n")
    PrintMatr(A, fo)
    fo.write("Меняем столбцы {0} и {1}\n".format(cmax + 1, cmin + 1))
    fo.write("Новая матрица:\n")
    PrintMatr(B, fo)
    fo.write("Сумма диагонали исходной матрицы: {0}\n".format(DiagSum(A)))
    fo.write("Сумма диагонали новой матрицы: {0}\n".format(DiagSum(B)))
fo.close()
print("Результат в файле 6 лаба 3 out.txt")
