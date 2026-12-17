import numpy as np
import matplotlib.pyplot as plt

alpha = -2.0
beta = 1.0

tmax = 10. # maximum time
dt = 0.001

x0 = 1. # initial position

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v):
    return - alpha*x - beta*x**3

def potential(x):
    return 0.5*alpha*x**2 + 0.25*beta*x**4

def energy(x, v):
    return 0.5*v**2 + potential(x)

def euler(x, v, t, dt):
    a = acc(x, v)
    x += v*dt
    v += a*dt
    t += dt

    return x, v, t

plt.figure()
vspace = np.arange(0.1, 4.0, 0.05)
Pplot = []
for v0 in vspace: 
    t = 0.0
    x = x0
    v = v0
    xplot = [x0]
    vplot = [v0]
    while t < tmax:
        xp = x # position before stepping
        x, v, t = euler(x, v, t, dt)
        xplot.append(x)
        vplot.append(v)
        if (xp <= x0 and x > x0) and t != dt:	# stop when we pass the initial value of x
            break

    plt.subplot(2, 1, 1)
    plt.plot(xplot, vplot, label=v0)
    plt.xlabel('x')
    plt.ylabel('$v_x$')
    P = interp(xp, t-dt, x, t, x0)
    Pplot.append(P)

plt.subplot(2, 1, 2)
plt.plot(vspace, Pplot)
plt.xlabel('velocity')
plt.ylabel('period')
plt.show()
