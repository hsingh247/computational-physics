import numpy as np
import matplotlib.pyplot as plt

def position(x):
    return x*np.sin(x)

def dposition(x):
    return np.sin(x) + x*np.cos(x)

def ddposition(x):
    return 2*np.cos(x) - x*np.sin(x)

def grad_desc(dfunc, x, alpha=0.01, tol=1e-6): # alpha is fixed in this case
    nsteps = 0
    while True:
        x -= alpha*dfunc(x) # substraction implies descent (finds minimum) / addition would imply ascent (finds maximum)
        nsteps += 1
        if abs(dfunc(x)) < tol: break # checks when the slope of function is close to 0 (minima or maxima)
        # for root finding, use abs(func(x)) < tol, determines when the y value is 0
    return x, nsteps

def newton(dfunc, ddfunc, x, tol=1e-6):
    nsteps = 0
    while True:
        x -= dfunc(x)/ddfunc(x) # ddfunc(x) is basically 1/alpha
        nsteps += 1
        if abs(dfunc(x)) < tol: break
    return x, nsteps

for i, guess in enumerate([5, 11, 17]):
    print(f'Root {i + 1}:')
    t = grad_desc(dposition, guess)
    print('Gradient descent root:', t)
    t = newton(dposition, ddposition, guess)
    print('Newton root:', t)

t = np.linspace(0, 25, 100)
y = position(t)
plt.figure()
plt.plot(t, y)
plt.axhline(0, color='k', ls='--')
plt.xlabel('t')
plt.ylabel('position')
plt.show()

