import numpy as np
from euler import euler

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

k = 4

def kdk(x, v, t, dt):
    v += v + 0.5*dt
    x += x + v*dt
    v += 0.5*acc(x)*dt
    t += dt
    
    