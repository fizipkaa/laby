from math import *

def f1(m, n):
    """ Первое выражение """
    z = (((m - 1) * sqrt(m) - (n - 1) * sqrt(n))
         / (sqrt(m**3 * n) + n * m + m**2 - m))
    return z

def f2(m, n):
    """ Второе выражение """
    z = (sqrt(m) - sqrt(n)) / m
    return z

fi = open("6 лаба 1 in.txt", "rt", encoding="utf-8")
fo = open("6 лаба 1 out.txt", "wt", encoding="utf-8")
line = fi.readline()   
line = fi.readline()   
fo.write("+========+========+==========+==========+===========+\n")
fo.write("I    M   I    N   I    Z1    I    Z2    I  Result   I\n")
fo.write("+========+========+==========+==========+===========+\n")
for line in fi:        
    if line == "\n":
        continue
    (a, b) = line.split()
    m = float(a)
    n = float(b)
    z1 = f1(m, n)
    z2 = f2(m, n)
    if isclose(z1, z2, rel_tol=1e-9, abs_tol=1e-9):
        res = "equal"
    else:
        res = "differ"
    fo.write("I {0:6.2f} I {1:6.2f} I {2:8.4f} I {3:8.4f} I {4:9s} I\n"
             .format(m, n, z1, z2, res))
    fo.write("+--------+--------+----------+----------+-----------+\n")
fi.close()             
fo.close()
