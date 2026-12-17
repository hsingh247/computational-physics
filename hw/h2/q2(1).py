import numpy as np
import helper

def U(x1, x2):
    return (-1/abs(x1 + 1) -1/abs(x1 - 2) -1/abs(x2 + 1) -1/abs(x2 - 2) -1/abs(x1 - x2))

def dU_dx1(x1, x2):
    return (-(x1 + 1)/abs(x1 + 1)**3 -(x1 - 2)/abs(x1 - 2)**3 -(x1 - x2)/abs(x1 - x2)**3)

def dU_dx2(x1, x2):
    return (-(x2 + 1)/abs(x2 + 1)**3 -(x2 - 2)/abs(x2 - 2)**3 -(x2 - x1)/abs(x2 - x1)**3)

def d2U_dx1dx1(x1, x2):
    return (2*(x1+1)**2 - abs(x1+1)**2)/abs(x1+1)**5 + (2*(x1-2)**2 - abs(x1-2)**2)/abs(x1-2)**5 + (2*(x1-x2)**2 - abs(x1-x2)**2)/abs(x1-x2)**5

def d2U_dx2dx2(x1, x2):
    return (2*(x2+1)**2 - abs(x2+1)**2)/abs(x2+1)**5 + (2*(x2-2)**2 - abs(x2-2)**2)/abs(x2-2)**5 + (2*(x2-x1)**2 - abs(x2-x1)**2)/abs(x2-x1)**5

def d2U_dx1dx2(x1, x2):
    return (abs(x1-x2)**2 - 2*(x1-x2)**2)/abs(x1-x2)**5

def h(x):
    x1, x2 = x
    return dU_dx1(x1, x2)**2 + dU_dx2(x1, x2)**2

def grad_h(x):
    x1, x2 = x
    dG_dx1 = 2*(dU_dx1(x1, x2)*d2U_dx1dx1(x1, x2) + dU_dx2(x1, x2)*d2U_dx1dx2(x1, x2))
    dG_dx2 = 2*(dU_dx2(x1, x2)*d2U_dx2dx2(x1, x2) + dU_dx1(x1, x2)*d2U_dx1dx2(x1, x2))

    return np.array([dG_dx1, dG_dx2])

guess = np.array([-0.5, 1.0])
xzero1, steps = helper.grad_desc(h, grad_h, guess)
print('gradient descent:', xzero1, ' steps:', steps)
guess = np.roll(guess, 1) 
xzero2, steps = helper.grad_desc(h, grad_h, guess)
print('gradient descent:', xzero2, ' steps:', steps)

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 6))
x1 = np.linspace(-1, 2, 100)
x2 = np.linspace(-1, 2, 100)
X1, X2 = np.meshgrid(x1, x2)
Z = h(np.array([X1, X2]))

plt.imshow(np.log10(Z + 1e-12), extent=(-1, 2, -1, 2), origin='lower')
plt.plot(xzero1[0], xzero1[1], 'rx')
plt.plot(xzero2[0], xzero2[1], 'rx')
plt.colorbar(label='$\log_{10} h$')
plt.xlabel('x1')
plt.ylabel('x2')
plt.show()
