import numpy as np
from scipy.special import jn
import matplotlib.pyplot as plt
import homework.h2.helper as helper

def position(s):
    return jn(0, s*s)

def dposition(s):
    return -2*s*jn(1, s*s)

brackets = [(1, 2), (2, 2.5), (2.5, 3)] 
for i, (xlow, xhigh) in enumerate(brackets):
    print(f'Root {i + 1}:')
    t = helper.bisect(position, xlow, xhigh, tol=1e-6)
    print('Bisection root:', t)
    t = helper.secant(position, xlow, xhigh, tol=1e-6)
    print('Secant root:', t)
    t = helper.nr(position, dposition, (xlow+xhigh)/2)
    print('Newton-Raphson root:', t)

t = np.linspace(0, 5, 100)
y = position(t)
plt.figure()
plt.plot(t, y)
plt.axhline(0, color='k', ls='--')
plt.xlabel('t')
plt.ylabel('position')
plt.show()
