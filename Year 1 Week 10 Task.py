import numpy as np
from matplotlib import pyplot as plt
from scipy.optimize import curve_fit


def cubic(x, a, b, c, d):
    return a * x**3 + b * x**2 + c * x + d


x_data, y_data = np.loadtxt("curve-data.csv", delimiter=",", unpack=True)

(a, b, c, d), _ = curve_fit(cubic, x_data, y_data)
print(f"y = ({a:.4f})x^3 + ({b:.4f})x^2 + ({c:.4f})x + ({d:.4f})")

x_fit = np.linspace(x_data.min(), x_data.max(), 200)
plt.scatter(x_data, y_data, label="Data")
plt.plot(x_fit, cubic(x_fit, a, b, c, d), color="red", label="Cubic fit")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Cubic curve fitted to the data")
plt.legend()
plt.show()
