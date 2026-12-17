import numpy as np

def func(x):
    return np.sin(x**2-3)

def dfunc(x):
    return 2*x*np.cos(x**2-3)

def nr(func, dfunc, x, tol=1e-6):
    nsteps = 0
    while True:
        xnew = x - func(x)/dfunc(x)
        nsteps += 1    
        x = xnew    
        if abs(func(xnew)) < tol: break
    return x, nsteps

root, nsteps = nr(func, dfunc, 1.29, tol=1e-6) #try 1.29 or 1.31

print(root, nsteps, np.sqrt(3))