import numpy as np
import matplotlib.pyplot as plt

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

# Initialization.

x0 = 0.0
v0 = 1.0
a  = -0.5

t = 0.0
x = x0
v = v0
tp = t
xp = x
dt = 0.1

tplot= [t]
xplot= [x]

# Main loop
while x >= 0.0:

    # save previous values for interpolation
    tp = t                
    xp = x

    # Take a step.
    x += v*dt + 0.5*a*dt*dt    # x = x + v + a
    v += a*dt                  # v = v + a
    t += dt

    tplot.append(t)
    xplot.append(x)

print( 'Interpolated root =', interp(xp, tp, x, t, 0.0))
print( 'Analytic solution =', (-v0-np.sqrt(v0**2-2*a*x0))/a)

plt.plot(tplot, xplot, 'r-')
plt.xlabel('t')
plt.ylabel('x')
plt.show()