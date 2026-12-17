import numpy as np
import matplotlib.pyplot as plt
from euler import euler
from implicit_euler import implicit_euler
from simple2 import take_a_step, potential, energy


E0 = 0
k = 4

dtPlot = []
dESimplePlot = []
dEExplicitPlot = []
dEImplicitPlot = []

dt = np.arange(-3, -1, 0.5)

while dt <= -1:

    (xs, vs, ts) = take_a_step(xs, vs, ts, dt)
    (xe, ve, te) = euler(xe, ve, te, dt)
    (xi, vi, ti) = implicit_euler(xi, vi, ti, dt)

    dESimplePlot.append(abs(energy(xs, vs) - E0))
    dEExplicitPlot.append(abs(energy(xe, ve) - E0))
    dEImplicitPlot.append(abs(energy(xi, vi) - E0))

    
plt.figure(figsize=(10, 4))
plt.subplot(1, 3, 1)
plt.plot(dt,dESimplePlot)
plt.loglog()
plt.xlabel('log(dt)')
plt.ylabel('log(dE)')

plt.subplot(1, 3, 2)
plt.plot(dt,dEExplicitPlot)
plt.loglog()
plt.xlabel('log(dt)')
plt.ylabel('log(dE)')

plt.subplot(1, 3, 3)
plt.plot(dt,dEImplicitPlot)
plt.loglog()
plt.xlabel('log(dt)')
plt.ylabel('log(dE)')
plt.show()