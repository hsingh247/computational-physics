import numpy as np

def f(x):
    return np.cos(x)

def fp(x):
    return -np.sin(x)

x = 1.0
dx = 1e-3
deriv = (f(x+dx)-f(x-dx))/(2*dx)
print(x, deriv, fp(x), abs(deriv-fp(x)))
