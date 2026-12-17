import numpy as np
import matplotlib.pyplot as plt

## Question 1
# # Parameters
# a = -1.5
# v0 = 1
# x0 = 0
# dt = 0.1

# # Create arrays for each coordinate
# t_vals = []
# x_vals = []

# t = 0

# #
# while True:
#     t += dt
#     x = x0 + v0*t + 0.5*a*t**2
    
#     t_vals.append(t)
#     x_vals.append(x)
    
#     if x < 0:
#         break

# # Plot
# plt.plot(t_vals, x_vals, marker='o')
# plt.axhline()
# plt.axvline()
# plt.xlabel('Time (t)')
# plt.ylabel('Position (x)')
# plt.title('Particle Motion (Vectorized)')
# plt.grid()
# plt.show()


import numpy as np
import matplotlib.pyplot as plt

# Grid
dx = 0.01
x = np.arange(0, 2, dx)
y = np.arange(0, 2, dx)
X, Y = np.meshgrid(x, y)

# Function
f = np.exp(-(X**2 + Y**2)/2) * np.sin(2*np.pi*X) * np.cos(2*np.pi*Y)

# Heatmap
plt.figure()
plt.imshow(f, extent=[0,2,0,2], origin='lower', aspect='auto')
plt.colorbar()
plt.title('f(x, y) Heatmap')
plt.xlabel('x')
plt.ylabel('y')
plt.show()