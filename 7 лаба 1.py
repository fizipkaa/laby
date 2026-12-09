from math import *
import turtle

def f(x):
    """ Функция по графику, вариант 20, R = 2 """
    if x <= 0:
        y = -x / 2
    elif x <= 2:
        y = 2 - sqrt(4 - x**2)
    elif x <= 4:
        y = sqrt(4 - (x - 2)**2)
    else:
        y = -(x - 4) / 2
    return y

def Line(x1, y1, x2, y2):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.goto(x2, y2)

def Text(x, y, s):
    turtle.penup()
    turtle.goto(x, y)
    turtle.write(s, align="center")

xn = float(input("X начальное (от -4 до 6): "))
xk = float(input("X конечное (до 6): "))
if xn < -4 or xk > 6 or xn >= xk:
    print("Неверный интервал, берем [-4; 6]")
    xn, xk = -4, 6

X = []
Y = []
for i in range(1001):
    x = xn + (xk - xn) * i / 1000
    X.append(x)
    Y.append(f(x))
ymin = min(min(Y), 0)
ymax = max(max(Y), 0)
if ymin == ymax:
    ymax = ymin + 1
dx = (xk - xn) / 10
dy = (ymax - ymin) / 10

turtle.setup(0.9, 0.9)
turtle.setworldcoordinates(xn - dx, ymin - dy, xk + dx, ymax + 2 * dy)
turtle.tracer(0)
turtle.hideturtle()

x0 = min(max(0, xn), xk)
Line(xn, 0, xk, 0)
Line(x0, ymin, x0, ymax)
for i in range(11):
    x = xn + i * dx
    y = ymin + i * dy
    Line(x, 0, x, dy / 8)
    Text(x, -dy / 2, "{0:.2f}".format(x))
    Line(x0, y, x0 + dx / 8, y)
    Text(x0 - dx / 3, y, "{0:.2f}".format(y))
Text(xk + dx / 2, 0, "X")
Text(x0, ymax + dy / 2, "Y")
Text((xn + xk) / 2, ymax + dy, "График функции, вариант 20")

turtle.color("blue")
turtle.pensize(3)
turtle.penup()
for i in range(len(X)):
    turtle.goto(X[i], Y[i])
    turtle.pendown()
turtle.update()
turtle.done()
