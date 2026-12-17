import numpy as np

def f(x):
    return np.cos(x)

def fp(x):
    return -np.sin(x)

x = 1.0
dx = 1e-3 # step size
deriv = (f(x+dx)-f(x))/dx # numerical derivative
print(x, deriv, fp(x), abs(deriv-fp(x))) # print x, numerical derivative, exact derivative, and absolute error