from math import * 
m = float(input('Введите m: ')) 
n = float(input('Введите n: ')) 
z1 = (((m - 1) * sqrt(m) - (n - 1) * sqrt(n)) /
      (sqrt(m**3 * n) + n * m + m**2 - m))
z2 = (sqrt(m) - sqrt(n)) / m 
print("z1 = {0:.4f}".format(z1)) 
print("z2 = {0:.4f}".format(z2))
