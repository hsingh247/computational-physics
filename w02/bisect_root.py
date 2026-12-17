import numpy as np

def func(x):
    return np.sin(x**2-3)

def bisect(func, xlow, xhigh, tol=1e-6):
    nsteps = 0
    while xhigh-xlow>tol:
        nsteps += 1
        xmid = (xlow+xhigh)/2
        fmid = func(xmid)
        if fmid*func(xlow) < 0:
            xhigh = xmid
        else:
            xlow = xmid
    return (xlow+xhigh)/2, nsteps        

root, steps = bisect(func, 0, 2)

print(root, steps, np.sqrt(3))