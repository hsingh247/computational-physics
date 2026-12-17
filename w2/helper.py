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

def nr(func, dfunc, x, tol=1e-8):
    nsteps = 0
    while True:
        x = x - func(x)/dfunc(x)
        nsteps += 1    
        if abs(func(x)) < tol: break
    return x, nsteps

def grad_desc(func, dfunc, x, alpha=0.01, tol=1e-6):
    nsteps = 0
    while True:
        x = x - alpha*dfunc(x)
        nsteps += 1
        if abs(dfunc(x)) < tol: break # for root finding, better to use abs(func(x)) < tol
    return x, nsteps

def newton(func, dfunc, ddfunc, x, tol=1e-6):
    nsteps = 0
    while True:
        x = x - dfunc(x)/ddfunc(x)
        nsteps += 1
        if abs(dfunc(x)) < tol: break
    return x, nsteps
