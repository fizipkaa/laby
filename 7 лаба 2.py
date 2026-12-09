from math import *
from random import uniform
import turtle

def Hit(x, y):
    """ Попадание в закрашенную область, вариант 20 """
    return y >= (x - 2)**2 - 3 and (0 <= y <= x or y <= -x)

def Line(x1, y1, x2, y2):
    turtle.penup()
    turtle.goto(x1, y1)
    turtle.pendown()
    turtle.goto(x2, y2)

def Text(x, y, s):
    turtle.penup()
    turtle.goto(x, y)
    turtle.write(s, align="center")

n = int(input("Количество испытаний (1..10000): "))
if n < 1 or n > 10000:
    n = 10000

turtle.setup(0.9, 0.9)
turtle.setworldcoordinates(-1, -4, 6, 7)
turtle.tracer(0)
turtle.hideturtle()

count = 0
for i in range(n):
    x = uniform(0, 5)
    y = uniform(-3, 5)
    turtle.penup()
    turtle.goto(x, y)
    if Hit(x, y):
        count += 1
        turtle.dot(3, "red")
    else:
        turtle.dot(3, "gray")

S = count / n * 40
Real = 21 * sqrt(21) / 6 - 4 * sqrt(3) + 5 * sqrt(5) / 6
error = abs(S - Real) / Real * 100

turtle.color("black")
Line(-0.5, 0, 5.5, 0)
Line(0, -3.5, 0, 5.5)
for i in range(6):
    Text(i, -0.35, str(i))
for i in range(-3, 6):
    if i != 0:
        Text(-0.2, i, str(i))
Text(5.7, 0, "X")
Text(0, 5.6, "Y")
Line(0, 0, 5, 5)
Line(0, 0, 3, -3)
turtle.penup()
for i in range(481):
    x = i / 100
    y = (x - 2)**2 - 3
    if y <= 5:
        turtle.goto(x, y)
        turtle.pendown()

result = "Площадь: {0:.3f}  точная: {1:.3f}  погрешность: {2:.2f}%".format(S, Real, error)
Text(2.5, 6.3, "Метод Монте-Карло, вариант 20")
Text(2.5, 5.9, result)
print(result)
turtle.update()
turtle.done()
