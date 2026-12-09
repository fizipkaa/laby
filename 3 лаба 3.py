from math import *
xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))
eps = float(input('Eps='))
print("+--------+---------+-----+")
print("I   X    I    Y    I   N I")
print("+--------+---------+-----+")
xt = xb
while xt <= xe:
    an = xt
    n = 0
    s = an
    while True:
        k = xt**2 * (2*n + 1)**2 / ((2*n + 2) * (2*n + 3))
        an = an * k
        s = s + an
        n = n + 1
        if abs(an) < eps:
            break
    y = pi/2 - s
    print("I{0: 7.2f} I{1: 8.4f} I{2: 4} I".format(xt, y, n))
    xt = xt + dx
print("+--------+---------+-----+")