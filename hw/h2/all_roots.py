
# x-axis: z
# y-axis: g(z)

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
            xhigh = xmid  # z2 = zm, shift z2 to zm
        else:
            xlow = xmid # otherwise, shift z1 to zm, z1 = zm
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

