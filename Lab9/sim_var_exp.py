import numpy as np
import matplotlib.pyplot as plt

L = 2
tests = 1000000
t = -1 * (1 / L) * np.log(1 - np.random.random(tests)) 

plt.hist(t, bins=50, density=True, edgecolor="black")
x = L * np.exp(-L * np.arange(5))
plt.plot(x)
print(x)
plt.show()