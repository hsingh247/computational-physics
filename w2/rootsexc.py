import numpy as np
from scipy.special import jn
import matplotlib.pyplot as plt

# x = J_0(0,t^2) (Bessel function)
# plot t in [0,5]
# use 3 method to find first 3 roots
# deriv of func: -2tjn(1,t^2)

def bisect(func, xlow, xhigh, tol=1e-6):
    """
    Bisect: finds roots on either side of function
    z1, estimate left side of function
    z2, estimate right side of function
    zm = (z1 + z2)/2   (zm = zmiddle)
    Adjust left/right estimates
    """
    nsteps = 0
    while xhigh-xlow>tol:  # stop when the difference between two points are close to 0
        nsteps += 1
        xmid = (xlow+xhigh)/2
        fmid = func(xmid)
        if fmid*func(xlow) < 0:  # if g(zm)*g(z1) < 0:
            xhigh = xmid  # z2 = zm, move 
        else:
            xlow = xmid # z1 = zm
    return (xlow+xhigh)/2, nsteps    

def secant(func, x1, x2, tol=1e-6, maxsteps=10):
    """
    secant: take two estimates (z1, z2), draw a line between their g(z)
    1. drop the previous estimate (e.g z1)
    2. z-value that crosses z-axis is z2
    3. (z1 -> z2), (z2 -> zsec)
    iterate until g(z2) < tol
    zsec = z1 + (0 - g(z))/(g(z1)-g(z2)) * (z2 - z1) 
    """
    nsteps = 0
    while abs(func(x2)) > tol:
        xsec = x1 - func(x1) * (x2 - x1) / (func(x2) - func(x1))
        nsteps += 1
        x1, x2 = x2, xsec
        if nsteps >= maxsteps:
            print('No convergence in secant after {} steps.'.format(nsteps))
            break   
    return xsec, nsteps 

def nr(func, dfunc, x, tol=1e-6):
    """
    nr: check the first derivative
    two estimates: f(zn) and g'(zn) 
    Derivative line touches z-axis, z-point becomes new z value
    """
    nsteps = 0
    while True:
        xnew = x - func(x)/dfunc(x)
        nsteps += 1    
        x = xnew
        if abs(func(xnew)) < tol: break
    return x, nsteps

t = np.arrange(0, 5)
func = jn(0, t^2)
root, steps = bisect(func, 0, 5)
plt.figure()
plt.plot(func, t)
plt.show()