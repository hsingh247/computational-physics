import numpy as np

def f(w,t):
    return t*np.cos(w*t)

def fi(w, t):
    return np.sin(w*t)

def basic(x, dx):
    sum = dx*f(x[:]).sum()
    return sum

def trapezoid(x, dx):
    sum = dx*f(x[0])/2.0 + dx*f(x[-1])/2.0
    sum += dx*f(x[1:-1]).sum()
    return sum

def simpson(x, dx):
    return dx*(f(x[0]) + 4*f(x[1:-1:2]).sum() + 2*f(x[2:-2:2]).sum() + f(x[-1]))/3

w = 1
dt = 0.01
n = 10

W = t*np.sin(t) + np.cos()