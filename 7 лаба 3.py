from math import *
import turtle

def Arccos(x, eps):
    """ arccos(x) через ряд, возвращает значение и число членов """
    s = x
    c = 1
    term = x
    n = 0
    k = 1
    while abs(term) >= eps:
        n += 1
        c = c * (2 * n - 1) / (2 * n) * x**2
        term = c * x / (2 * n + 1)
        s += term
        k += 1
    return (pi / 2 - s, k)

def Line(x1, y1, x2, y2):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.goto(x2, y2)

def Text(x, y, s):
    turtle.penup()
    turtle.goto(x, y)
    turtle.write(s, align="center")

xn = float(input("X начальное (больше -1): "))
xk = float(input("X конечное (меньше 1): "))
if xn <= -1 or xk >= 1 or xn >= xk:
    print("Неверный интервал, берем [-0.99; 0.99]")
    xn, xk = -0.99, 0.99
eps = 0.001

X = []
Y = []
for i in range(501):
    x = xn + (xk - xn) * i / 500
    X.append(x)
    Y.append(Arccos(x, eps)[0])
ymin = 0
ymax = max(Y)
dx = (xk - xn) / 10
dy = (ymax - ymin) / 10

turtle.setup(0.9, 0.9)
turtle.setworldcoordinates(xn - dx, ymin - dy, xk + dx, ymax + 2 * dy)
turtle.tracer(0)
turtle.hideturtle()

x0 = min(max(0, xn), xk)
Line(xn, 0, xk, 0)
Line(x0, 0, x0, ymax)
for i in range(11):
    x = xn + i * dx
    y = i * dy
    Line(x, 0, x, dy / 8)
    Text(x, -dy / 2, "{0:.2f}".format(x))
    Line(x0, y, x0 + dx / 8, y)
    Text(x0 - dx / 3, y, "{0:.2f}".format(y))
Text(xk + dx / 2, 0, "X")
Text(x0, ymax + dy / 2, "Y")
Text((xn + xk) / 2, ymax + dy, "y = arccos(x), ряд, eps = 0.001")

turtle.color("blue")
turtle.pensize(3)
turtle.penup()
for i in range(len(X)):
    turtle.goto(X[i], Y[i])
    turtle.pendown()
turtle.update()
turtle.done()
