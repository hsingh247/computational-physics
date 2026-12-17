import numpy as np
import matplotlib.pyplot as plt

# y-axis = x
# x-axis = t

def interp(x0, t0, x1, t1, t):
    return x0 + (x1 - x0) * (t - t0) / (t1 - t0)  # -> x = mt
    #  y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)    -> y = mx
    #  y - y0 = ((y1 - y0) / (x1 - x0)) * (x - x0)  -> y = mx

x0 = 0
t0 = 0

x1 = 5
t1 = 1

t = np.linspace(t0, t1, 10)
x = interp(x0, t0, x1, t1, t)

plt.figure()
plt.scatter(t0, x0, c='r')
plt.scatter(t1, x1, c='r')
plt.plot(t, x)
plt.scatter(t, x)
plt.xlabel('t')
plt.ylabel('x')
plt.show()