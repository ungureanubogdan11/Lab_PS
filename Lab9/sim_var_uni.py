import numpy as np
import matplotlib.pyplot as plt

a = 5
b = 10
tests = 1000000
x = np.random.random(tests) * (b - a) + a

plt.hist(x, bins=1000, edgecolor="black")
plt.show()