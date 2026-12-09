x = float(input('X='))
y = float(input('Y='))
if y >= (x - 2)**2 - 3 and ((0 <= y <= x) or (y <= -x)):
    print("Точка X={0:.2f} Y={1:.2f} попадает в область.".format(x, y))
else:
    print("Точка X={0:.2f} Y={1:.2f} не попадает в область.".format(x, y))