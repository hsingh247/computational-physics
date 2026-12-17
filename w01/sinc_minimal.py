import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0.01, 10, 0.1)
y = np.sin(x)/x

plt.plot(x,y)
plt.show()