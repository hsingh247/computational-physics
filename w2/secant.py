import numpy as np

def func(x):
    return np.sin(x**2-3)

def secant(func, x1, x2, tol=1e-6, maxsteps=10):
    nsteps = 0
    while abs(func(x2)) > tol:
        xsec = x1 - func(x1) * (x2 - x1) / (func(x2) - func(x1))
        nsteps += 1
        x1, x2 = x2, xsec
        if nsteps >= maxsteps:
            print('No convergence in secant after {} steps.'.format(nsteps))
            break   
    return xsec, nsteps       

root, steps = secant(func, 1, 2)

print(root, steps, np.sqrt(3))