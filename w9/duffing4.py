import numpy as np
import matplotlib.pyplot as plt

alpha = -2.0
beta = 1.0
delta = 0.3 # damping
omega = 1.5 # driving frequency

tmax = 300. # maximum time
dt = 0.01
vis_from = 50.

x0 = 1. # initial position
v0 = 1.5 # initial velocity

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v, t):
    return - alpha*x - beta*x**3 - delta*v + gamma*np.cos(omega*t)

def dacc_dx(x, v):
    return - alpha - 3*beta*x**2

def euler(x, v, t, dt):
    a = acc(x, v, t)
    x += v*dt
    v += a*dt
    t += dt
    return x, v, t

plt.figure()

method = euler
gamma_list = [-0.2,-0.5,-0.55,-0.7,-0.87,-0.97] 
for i, gamma in enumerate(gamma_list): 
    t = 0.
    tplot = []
    xplot = []
    vplot = []
    x = x0
    v = v0
    while t < tmax:
        x, v, t = method(x, v, t, dt)
        if t > vis_from:
            xplot.append(x)
            vplot.append(v)

    plt.subplot(3, 2, i+1)
    plt.plot(xplot, vplot)
    plt.xlabel('x')
    plt.ylabel('$v_x$')
    plt.title('gamma = ' + str(gamma))
    plt.tight_layout()
plt.show()
