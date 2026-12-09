from random import *
n = int(input("Элементов в массиве (N<=30) N: "))
if n > 30:
    n = 30
elif n < 5:
    n = 5
mas = []
print("Начальное состояние")
for i in range(n):
    mas.append(uniform(-5, 5))
    print("{0: 7.3f}".format(mas[i]), end=" ")
print()
p = 1.0
k = 0
for i in range(n):
    if mas[i] > 0:
        p = p * mas[i]
        k = k + 1
imin = 0
for i in range(1, n):
    if mas[i] < mas[imin]:
        imin = i
s = 0.0
for i in range(imin):
    s = s + mas[i]
for start in range(2):
    for i in range(start, n, 2):
        m = i
        for j in range(i + 2, n, 2):
            if mas[j] < mas[m]:
                m = j
        t = mas[i]
        mas[i] = mas[m]
        mas[m] = t
print("Конечное состояние")
for i in range(n):
    print("{0: 7.3f}".format(mas[i]), end=" ")
print()
if k > 0:
    print("Произведение положительных = {0:.3f}".format(p))
else:
    print("Положительных элементов нет")
print("Минимальный элемент: номер {0}".format(imin + 1))
print("Сумма элементов до минимального = {0:.3f}".format(s))