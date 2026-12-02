import numpy as np
import matplotlib.pyplot as plt

a = -np.pi / 2
b = np.pi / 2
tests = 1000000
gama = 1
x0 = 0
x = gama * np.tan(np.random.random(tests) * (b - a) + a) + x0

plt.hist(x, bins=50, density=True, edgecolor="black", range=(-50, 50))
plt.show()