import numpy as np
import matplotlib.pyplot as plt

alpha = -2.0
beta = 1.0
gamma = -0.2 # driving amplitude
delta = 0.3 # damping
omega = 1. # driving frequency

tmax = 20. # maximum time
dt = 0.001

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

def implicit_euler(x, v, t, dt, alpha=0.01, tol=1e-6):
    def R(x, x_new, v, v_new, t, dt):
        R_x = x_new - x - v_new*dt
        R_v = v_new - v - acc(x_new, v_new, t+dt)*dt
        return np.array([R_x, R_v])

    def dh(x, x_new, v, v_new, dt):
        R_x, R_v = R(x, x_new, v, v_new, t, dt)
        dR_dx = 2*R_x - 2*R_v*dt*dacc_dx(x_new, v_new)
        dR_dv = 2*R_v - 2*R_x*dt
        return np.array([dR_dx, dR_dv])
    
    x_new, v_new, _ = euler(x, v, t, dt) 
    z = np.array([x_new, v_new])
    while True:
        z -= alpha*dh(x, x_new, v, v_new, dt)
        x_new, v_new = z
        if np.linalg.norm(R(x, x_new, v, v_new, t, dt)) < tol: break
    t += dt
    x, v = z
    return x, v, t

plt.figure(figsize=(10, 10))

for i, method in enumerate([euler, implicit_euler]): 
    t = 0
    tplot = [t]
    xplot = [x0]
    vplot = [v0]
    x = x0
    v = v0
    while t < tmax:
        x, v, t = method(x, v, t, dt)
        tplot.append(t)
        xplot.append(x)
        vplot.append(v)

    plt.subplot(2, 2, 2*i+1)
    plt.plot(tplot, xplot)
    plt.xlabel('t')
    plt.ylabel('x')

    plt.subplot(2, 2, 2*i+2)
    plt.plot(xplot, vplot)
    plt.xlabel('x')
    plt.ylabel('$v_x$')

plt.show()
