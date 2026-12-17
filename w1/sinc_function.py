import numpy as np
import matplotlib.pyplot as plt

def sinc(x):
    x = np.sin(x)/x
    return x

a = np.arange(0.1, 10, 0.1)
b = []
for i in range(len(a)):
    b.append(sinc(a[i]))

plt.plot(a, b/np.max(b))
plt.show()
