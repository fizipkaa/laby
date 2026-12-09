import os

def Product(a):
    """ Произведение положительных элементов """
    p = 1
    count = 0
    for x in a:
        if x > 0:
            p *= x
            count += 1
    if count == 0:
        p = 0
    return p

def SumBeforeMin(a):
    """ Сумма элементов до минимального """
    imin = 0
    for i in range(len(a)):
        if a[i] < a[imin]:
            imin = i
    s = 0
    for i in range(imin):
        s += a[i]
    return s

def SortParts(a):
    """ Сортировка отдельно четных и нечетных мест """
    b = a[:]
    for start in (0, 1):
        for i in range(start, len(b), 2):
            for j in range(i + 2, len(b), 2):
                if b[j] < b[i]:
                    b[i], b[j] = b[j], b[i]
    return b

folder = os.path.dirname(os.path.abspath(__file__))
fi = open(os.path.join(folder, "6 лаба 2 in.txt"), "rt", encoding="utf-8")
A = []
for s in fi.read().split():
    A.append(float(s))
fi.close()

fo = open(os.path.join(folder, "6 лаба 2 out.txt"), "wt", encoding="utf-8")
if len(A) == 0:
    fo.write("Массив пустой\n")
else:
    fo.write("Исходный массив: {0}\n".format(A))
    fo.write("Произведение положительных: {0:.4f}\n".format(Product(A)))
    fo.write("Сумма до минимального: {0:.4f}\n".format(SumBeforeMin(A)))
    fo.write("После сортировки: {0}\n".format(SortParts(A)))
fo.close()
print("Результат в файле 6 лаба 2 out.txt")
