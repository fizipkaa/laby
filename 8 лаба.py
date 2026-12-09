import os
from tkinter import *

def Diagram(dates, days, values, fill):
    """ Трехмерная столбиковая диаграмма """
    root = Tk()
    root.title("Лабораторная 8, вариант 20")
    w = int(root.winfo_screenwidth() * 0.85)
    h = int(root.winfo_screenheight() * 0.8)
    c = Canvas(root, width=w, height=h, bg="white")
    c.pack()

    left = 90
    bottom = h - 90
    step = (w - left - 60) / days
    bw = step * 0.6
    d = step * 0.25
    top = max(values) * 1.1
    k = (bottom - 80) / top

    c.create_text(w / 2, 30, text="Курс немецкой марки к рублю", font=("Arial", 16))
    c.create_line(left, bottom, w - 20, bottom, arrow=LAST)
    c.create_line(left, bottom, left, 50, arrow=LAST)
    c.create_text(left, 35, text="Рублей за 1 DM")
    c.create_text(w - 40, bottom + 70, text="Дата")
    for i in range(11):
        v = top * i / 10
        y = bottom - v * k
        c.create_line(left - 5, y, left, y)
        c.create_text(left - 35, y, text="{0:.2f}".format(v))

    for i in range(days):
        x = left + i * step + step * 0.1
        y = bottom - values[i] * k
        c.create_rectangle(x, y, x + bw, bottom, fill="steelblue", stipple=fill)
        c.create_polygon(x, y, x + d, y - d, x + bw + d, y - d, x + bw, y,
                         fill="lightblue", outline="black", stipple=fill)
        c.create_polygon(x + bw, y, x + bw + d, y - d, x + bw + d, bottom - d,
                         x + bw, bottom, fill="navy", outline="black", stipple=fill)
        c.create_text(x + bw / 2, bottom + 35, text=dates[i], angle=90)

    root.mainloop()

folder = os.path.dirname(os.path.abspath(__file__))
dates = []
values = []
fi = open(os.path.join(folder, "8 лаба in.txt"), "rt", encoding="utf-8")
for line in fi:
    if line.strip() != "":
        (a, b) = line.split()
        dates.append(a)
        values.append(float(b))
fi.close()

days = int(input("Количество дней (1..{0}): ".format(len(dates))))
if days < 1 or days > len(dates):
    days = len(dates)
code = input("Заполнитель (0 - сплошной, 1 - gray75, 2 - gray50): ")
fill = ""
if code == "1":
    fill = "gray75"
elif code == "2":
    fill = "gray50"
Diagram(dates[:days], days, values[:days], fill)
