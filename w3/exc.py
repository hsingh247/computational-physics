import numpy as np
import matplotlib.pyplot as plt
import grad_desc
import newton

def f(t):
    return t*np.sin(t)

def fp(t):
    return np.sin(t) + t*np.cos(t)

def fpp(t):
    return 2*np.cos(t) - t*np.sin(t)

t = 3.
t, nsteps = grad_desc(f, fp, t)
print(t, nsteps)

# plotting
plt.figure()
plt.plot(t, f(t), 'o')  # minimum point

x_vals = np.linspace(0, 10, 100)
plt.plot(x_vals, f(x_vals))

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Gradient Descent on f(t) = t*sin(t)')
plt.show()