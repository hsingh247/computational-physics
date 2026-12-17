import numpy as np
import matplotlib.pyplot as plt

# FUNCTION DEFINITIONS ==============================

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v):
    return -k*x

def dacc_dx(x, v):
    return -k

def potential(x):
    return 0.5*k*x*x

def energy(x, v):
    return potential(x) + 0.5*v*v

def implicit_euler(x, v, t, dt, alpha=0.01, tol=1e-6):   # Backward
    def h(x, x_new, v, v_new, dt):
        R_x = x_new - x - v_new*dt
        R_v = v_new - v - acc(x_new, v_new)*dt
        return np.array([R_x, R_v])

    def dh(x, x_new, v, v_new, dt):
        R_x, R_v = h(x, x_new, v, v_new, dt)
        dR_dx = 2*R_x - 2*R_v*dt*dacc_dx(x_new, v_new)
        dR_dv = 2*R_v - 2*R_x*dt
        return np.array([dR_dx, dR_dv])
    
    x_new = x #current value is guess
    v_new = v #current value is guess
    z = np.array([x_new, v_new])
    
    while True:
        z -= alpha*dh(x, x_new, v, v_new, dt) # (root finding; gradient descent)
        x_new, v_new = z
        if np.linalg.norm(h(x, x_new, v, v_new, dt)) < tol: break # Option 1. When the residuals equals 0 
        # Option 2. sqrt() 
        # Option 3. find max error in interval and should be less than tolderance [Rxi, Rvi] < tol
    t += dt
    x, v = z
    return x, v, t

# Define constants and initial conditions

x0 = 0.
v0 = 3.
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

    (x, v, t) = implicit_euler(x, v, t, dt)

    tplot.append(t)
    xplot.append(x)
    eplot.append(energy(x,v))

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(tplot,xplot)
plt.xlabel('t')
plt.ylabel('x')

plt.subplot(1, 2, 2)
plt.plot(tplot,eplot)
plt.xlabel('t')
plt.ylabel('Energy')
plt.show()