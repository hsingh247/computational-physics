import numpy as np
import matplotlib.pyplot as plt

# FUNCTION DEFINITIONS ==============================

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

# Particle Acceleration
def acc(x, v):
    return -k*x

# Potential - calculated from acceleration
def potential(x):
    return 0.5*k*x*x

# Total Energy
def energy(x, v):
    return potential(x) + 0.5*v*v

def take_a_step(x, v, t, dt):

    # Set the acceleration.
    a = acc(x, v)

    # Take the time step.
    x += v*dt + 0.5*a*dt*dt
    v += a*dt
    t += dt

    return x, v, t

# Define constants and initial conditions

x0 = 0
v0 = 3
k  = 6
dt = 0.05

# Initialize the system.

t    = 0
x    = x0
v    = v0
tmax = 2*np.pi

# To plot the energy and x
tplot = [t]
xplot = [x]
eplot = [energy(x, v)]

# Main loop
while t <= tmax:

    (x, v, t) = take_a_step(x, v, t, dt)

    tplot.append(t)
    xplot.append(x)
    eplot.append(energy(x,v))

# plt.figure(figsize=(10, 4))
# plt.subplot(1, 2, 1)
# plt.plot(tplot,xplot)
# plt.xlabel('t')
# plt.ylabel('x')

# plt.subplot(1, 2, 2)
# plt.plot(tplot,eplot)
# plt.xlabel('t')
# plt.ylabel('Energy')
# plt.show()