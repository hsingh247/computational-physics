import numpy as np
import matplotlib.pyplot as plt


def acc(x):
    return -3*(x**3 - x)

def explicit(x, v, t, dt):
    a = acc(x)
    x += v*dt
    v += a*dt
    t += dt
    return x, v, t

def interp(t0, x0, t1, x1, t):
    return x0 + (x1 - x0) * (t - t0) / (t1 - t0)

def grad_asc(f, df, x, alpha=0.001, tol=1e-6):
    n = 0
    while True:
        x += alpha*df(x)
        n += 1
        if abs(df(x)) < tol: return x, n

def max_T():
    
    # df = (f(x+dx)-f(x-dx))/(2*dx)
    # grad_asc(f, df, v1=2)
    return 0

x0 = 0
v1 = 2
v2 = -3
t0 = 0
dt = 0.001

x1plot = [x0]
x2plot = [x0]
tplot = [t0]

x1 = x0
x2 = x0
t = t0

# Question 1

while t <= 2*np.pi:
    
    x1_prev, x2_prev, t_prev = x1, x2, t0
     
    x1, v1, t = explicit(x1, v1, t, dt)
    x2, v2, t = explicit(x2, v2, t, dt)    
    
    x1plot.append(x1)
    x2plot.append(x2)
    tplot.append(t)
    
    if abs(x1 - x2) < 0.01:
        T = interp(t_prev, x1_prev, t, x1, t0)
        
print(f"Period: {T}\n")
print(f"x1: {x1}, x2: {x2}")


# Question 2

# d = (f(x+dx)-f(x-dx))/(2*dx)
dv = ((v1 + dt) - (v1 - dt)) / (2 * dt)

Tmax = 0

if dv < 0.001:
    while True:
        if T > Tmax:
            x = grad_asc(v2, dv, v1)
            break

print(x)

plt.figure(figsize=(10,4))
plt.subplot(1, 2, 1)
plt.plot(x1plot, tplot, color="red")
plt.axhline()
plt.xlabel("Time (t)")
plt.ylabel("Position (x1)")

plt.subplot(1, 2, 2)
plt.plot(x2plot, tplot)
plt.axhline()
plt.xlabel("Time (t)")
plt.ylabel("Position (x2)")
plt.show()