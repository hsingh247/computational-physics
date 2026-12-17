import numpy as np
import matplotlib.pyplot as plt

def acc(x, v):
    return -k*x

def acc_dot(x, v):
    return -k*v

def dacc_dx(x, v):
    return -k

def potential(x):
    return 0.5*k*x*x

def energy(x, v):
    return potential(x) + 0.5*v*v

def euler(x, v, t, dt):
    a = acc(x, v)
    x += v*dt
    v += a*dt
    t += dt
    return x, v, t

def implicit_euler(x, v, t, dt, alpha=0.01, tol=1e-6):

    def R(x, x_new, v, v_new, dt):
        R_x = x_new - x - v_new*dt
        R_v = v_new - v - acc(x_new, v_new)*dt
        return np.array([R_x, R_v])

    def dh(x, x_new, v, v_new, dt):
        R_x, R_v = R(x, x_new, v, v_new, dt)
        dR_dx = 2*R_x - 2*R_v*dt*dacc_dx(x_new, v_new)
        dR_dv = 2*R_v - 2*R_x*dt
        return np.array([dR_dx, dR_dv])

    x_new = x
    v_new = v
    z = np.array([x_new, v_new])

    while True:
        z -= alpha*dh(x, x_new, v, v_new, dt)
        x_new, v_new = z

        if np.linalg.norm(R(x, x_new, v, v_new, dt)) < tol:
            break

    t += dt
    x, v = z

    return x, v, t

def verlet(x, v, t, dt):
    a = acc(x, v)
    x += v*dt + 0.5*a*dt**2
    v += 0.5*(acc(x, v) + a)*dt
    t += dt
    return x, v, t

def kdk(x, v, t, dt):
    v += 0.5*acc(x, v)*dt
    x += v*dt
    v += 0.5*acc(x, v)*dt
    t += dt
    return x, v, t

def dkd(x, v, t, dt):
    x += 0.5*v*dt
    v += acc(x, v)*dt
    x += 0.5*v*dt
    t += dt
    return x, v, t

# =========================================================

k = 6
dt = 0.01
x0 = 0.
v0 = 3.
tmax = 2*np.pi*5

methods = [euler, implicit_euler, verlet, kdk, dkd]
lss = ['-', '-', '-', '--', ':']

plt.figure(figsize=(14, 6))
ax1 = plt.subplot(1, 2, 1)
ax2 = plt.subplot(1, 2, 2)

for i, method in enumerate(methods):

    t = 0
    x = x0
    v = v0

    E0 = energy(x, v)

    tplot = []
    xplot = []
    errplot = []

    while t <= tmax:

        x, v, t = method(x, v, t, dt)
        E = energy(x, v)
        rel_error = abs((E - E0) / E0)

        tplot.append(t)
        xplot.append(x)
        errplot.append(np.log10(rel_error))

    ax1.plot(tplot, xplot, label=method.__name__, linestyle=lss[i])
    ax2.plot(tplot, errplot, label=method.__name__, linestyle=lss[i])

ax1.set_xlabel('t')
ax1.set_ylabel('x')
ax1.legend()

ax2.set_xlabel('t')
ax2.set_ylabel(r'$\log_{10}$(energy error)')
ax2.legend()

plt.show()