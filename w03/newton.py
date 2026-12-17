import numpy as np
import matplotlib.pyplot as plt


"""
if f(x) is a function that contains a graph with +-y values and g = f^2,
g would be the square of f where all y values are now positive,
all crossovers across x axis become minimum values: g(x) = 0
becomes a root finding problem to minimization

from newton-rapson method: Eq g -> f'
to find roots of f in practice, use GD on g

"""

def f(x):
    return np.sin(x)/x

def fp(x):
    return (x*np.cos(x)-np.sin(x))/x**2

def fpp(x):
    return (-x**2*np.sin(x) - 2*x*np.cos(x) + 2*np.sin(x)) / x**3

def newton(func, dfunc, ddfunc, x, tol=1e-6):
    nsteps = 0
    while True:
        x = x - dfunc(x)/ddfunc(x) # ddfunc(x) is basically 1/alpha
        nsteps += 1
        if abs(dfunc(x)) < tol: break
    return x, nsteps

x = 3.
x, step = newton(f, fp, fpp, x)

print(x)
print(f"Number of steps: {step}")

plt.figure()
plt.plot(x, f(x), 'o')
x = np.linspace(0.1, 10, 100)
plt.plot(x, f(x)) 
plt.xlabel('x')
plt.ylabel('f(x)')  
plt.show()