import math

from matplotlib import pyplot as plt


def f(x, y):
    return 2 * x**2 * y


def y(x):
    return math.exp(2 * x**3 / 3)


x0, y0 = 0, 1
h = 0.05
num_steps = 20

x_values, y_values = [x0], [y0]
xn, yn = x0, y0
for i in range(num_steps):
    xnext = xn + h
    ynext = yn + h * f(xn, yn)
    print(f"x = {xnext:.2f}, y = {ynext:.5f}")
    x_values.append(xnext)
    y_values.append(ynext)
    xn, yn = xnext, ynext

error = 100 * (yn - y(xn)) / y(xn)
print(f"Percentage error at x = {xn:.2f}: {error:.2f}%")

exact_values = [y(x) for x in x_values]
plt.plot(x_values, y_values, label="Euler approximation")
plt.plot(x_values, exact_values, label="Exact solution")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Euler's method for dy/dx = 2x^2 y")
plt.legend()
plt.show()
