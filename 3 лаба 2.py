from random import *
print("    X       Y   Res")
print("-------------------")
for n in range(10):
    x = uniform(0, 5)
    y = uniform(-3, 5)
    if y >= (x - 2)**2 - 3 and ((0 <= y <= x) or (y <= -x)):
        flag = 1
    else:
        flag = 0
    print("{0: 7.2f} {1: 7.2f}".format(x, y), end=" ")
    if flag:
        print("да")
    else:
        print("нет")