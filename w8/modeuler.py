import numpy as np
import matplotlib.pyplot as plt


def acc(x, v):
    return -alpha*x - beta*x**3

def potential(x):
    return 0.5*alpha*x**2 + 0.25*beta*x**4

def energy(x, v):
    return potential(x) + 0.5 * v * v

def euler(x, v, t, dt):
    a = acc(x, v)
    x += v * dt
    v += a * dt
    t += dt
    return x, v, t

x0 = 1.
v0 = 1.5
k = 6
t = 0.
tmax = 2 * np.pi
dt = 0.01

alpha = -2
beta = 1

xplot = []
vplot = []
tplot = []
Eplot = []

while t <= tmax:
    
    xplot.append(x)
    vplot.append(v)
    tplot.append(t)
    Eplot.append(energy(x, v))
    
    x, v, t = euler(x, v, t, dt)


fig, ax = plt.subplots(3, 1, figsize=(8, 10))

# ax is an array of axes objects:
# ax[0], ax[1], ax[2]

# ---- x vs t ----
ax[0].plot(tplot, xplot)
ax[0].set_title("x vs t")
ax[0].set_xlabel("t")
ax[0].set_ylabel("x")
ax[0].grid(True)


# ---- E vs t ----
ax[1].plot(tplot, Eplot)
ax[1].set_title("E vs t")
ax[1].set_xlabel("t")
ax[1].set_ylabel("Energy")
ax[1].grid(True)


# ---- v vs x (phase space) ----
ax[2].plot(xplot, vplot)
ax[2].set_title("v vs x")
ax[2].set_xlabel("x")
ax[2].set_ylabel("v")
ax[2].grid(True)


# Prevent overlapping labels
plt.tight_layout()

plt.show()