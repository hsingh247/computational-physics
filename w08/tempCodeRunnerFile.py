import numpy as np
import matplotlib.pyplot as plt

alpha = -2.0
beta = 1.0

tmax = 100. # maximum time
dt = 0.01

t = 0.0 # zero time
x0 = 1. # initial position
v0 = 1.5 # initial velocity

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v):
    return - alpha*x - beta*x**3

def potential(x):
    return 0.5*alpha*x**2 + 0.25*beta*x**4

def energy(x, v):
    return 0.5*v**2 + potential(x)

def euler(x, v, t, dt):
    # Set the acceleration.
    a = acc(x, v)

    # Take the time step.
    x += v*dt
    v += a*dt
    t += dt

    return x, v, t

tplot = [t]
xplot = [x0]
vplot = [v0]
eplot = [energy(x0, v0)]
x = x0
v = v0
while t < tmax:
    xp = x # position before stepping
    vp = v # velocity before stepping
    x, v, t = euler(x, v, t, dt)
    tplot.append(t)
    xplot.append(x)
    vplot.append(v)
    eplot.append(energy(x, v))
    if (xp <= x0 and x > x0) and t != dt:	# stop when we pass the initial value of x
        break

# Interpolate to find v at x = x0.
vint = interp(xp, vp, x, v, x0)
print('vint =', vint, 'err =', abs((vint-v0)/v0))

plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plt.plot(tplot, xplot)
plt.xlabel('t')
plt.ylabel('x')

plt.subplot(1, 3, 2)
plt.plot(xplot, vplot)
plt.xlabel('x')
plt.ylabel('$v_x$')

plt.subplot(1, 3, 3)
plt.plot(tplot, eplot)
plt.xlabel('t')
plt.ylabel('Energy')
plt.show()