import numpy as np
import matplotlib.pyplot as plt 

# Parameters
a = -1.5
dt = 0.1

# Initial conditions
t = 0
y = 0
v = 1

# Store values
t_vals = []
y_vals = []
v_vals = []

# Simple Iteration Scheme
while y >= 0:

    # Store current state
    t_vals.append(t)
    y_vals.append(y)
    v_vals.append(v)

    # Update using iteration scheme
    y_new = y + v*dt + 0.5*a*dt**2
    v_new = v + a*dt
    t_new = t + dt

    # Replace old values with new values
    y = y_new
    v = v_new
    t = t_new



plt.figure(figsize=(8,6))

plt.subplot(2,1,1)
plt.ylabel("Position")
plt.xlabel("Time")

plt.subplot(2,1,2)
plt.ylabel("Velocity")
plt.xlabel("Time")

plt.show()