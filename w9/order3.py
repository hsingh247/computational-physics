import numpy as np
import matplotlib.pyplot as plt

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v):
    return -k * x

def dacc_dx(x, v):
    return -k

def acc_dot(x, v):
    return -k * v

def potential(x):
    return 0.5 * k * x * x

def energy(x, v):
    return potential(x) + 0.5 * v * v

def simple(x, v, t, dt):
    a = acc(x, v)
    x += v * dt + 0.5 * a * dt * dt
    v += a * dt
    t += dt
    return x, v, t

def euler(x, v, t, dt):
    a = acc(x, v)
    x += v * dt
    v += a * dt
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
    
    x_new = x #current value is guess
    v_new = v #current value is guess
    z = np.array([x_new, v_new])
    while True:
        z -= alpha*dh(x, x_new, v, v_new, dt)
        x_new, v_new = z
        if np.linalg.norm(R(x, x_new, v, v_new, dt)) < tol: break
    t += dt
    x, v = z
    return x, v, t

def jerk(x, v, t, dt):
    a = acc(x, v)
    dota = acc_dot(x, v)

    x += v*dt + 0.5*a*dt**2.
    v += a*dt + 0.5*dota*dt**2.
    t += dt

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


if __name__ == "__main__":
    x0 = 0.
    v0 = 3.
    k = 6
    tmax = 2 * np.pi

    logdt_list = np.arange(-3, -1, 0.5)
    methods = [simple, euler, implicit_euler, jerk, verlet, kdk, dkd]

    fig, axes = plt.subplots(3, 3, figsize=(15, 15))

    for i, method in enumerate(methods):
        err_list = []
        for logdt in logdt_list:
            t = 0
            x = x0
            v = v0
            dt = 10.**logdt

            E0 = energy(x, v)
            E_err_max = 0
            while t <= tmax:
                x, v, t = method(x, v, t, dt)
                E_err = np.abs(energy(x, v) - E0)
                if E_err > E_err_max:
                    E_err_max = E_err
            err_list.append(np.log10(E_err_max))

        plt.subplot(3, 3, i+1)
        plt.plot(logdt_list, err_list, marker='o')
        plt.title(method.__name__)
        plt.xlabel('log10(dt)')
        plt.ylabel('log10(E_max)')

        slope = (err_list[0] - err_list[-1]) / (logdt_list[0] - logdt_list[-1])
        print('Order of method {}: {}'.format(method.__name__, slope))

    plt.show()