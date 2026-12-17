import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x*np.cos(x)

def fi(x):
    return x*np.sin(x) + np.cos(x)

def basic(x, dx):
    sum = dx*f(x[:]).sum()
    return sum     

def trapezoid(x, dx):
    sum = dx*(f(x[0])/2.0 + f(x[1:-1]).sum() + f(x[-1])/2.0)
    return sum

def simpson(x, dx):
    return dx*(f(x[0]) + 4*f(x[1:-1:2]).sum() + 2*f(x[2:-2:2]).sum() + f(x[-1]))/3
             
xmin = 0.0
xmax = 2.0
dx = 1e-2

plt.figure()

for choice in range(3):
    if choice == 0:
        integrate = basic
        label = 'basic'
    elif choice == 1:
        integrate = trapezoid
        label = 'trapezoid'
    else:
        integrate = simpson
        label = 'simpson'

    n = int((xmax - xmin)/dx)
    x = np.linspace(xmin, xmax, n+1)
    num_int = integrate(x, dx)
    true_int = fi(xmax)-fi(xmin)
    error = abs(num_int-true_int)
    print(num_int, true_int, error)
