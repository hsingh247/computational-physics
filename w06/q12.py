import matplotlib.pyplot as plt

def interp(x0, y0, x1, y1, x):
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def acc(x, v):
    return -k * (x**3 - x)

def euler(x, v, t, dt):
    a = acc(x, v)
    x += v*dt 
    v += a*dt
    return x,v

# question 1
k  = 3.0
t  = 0.0
x1 = 0.0
v1 = 2.0
x2 = 0.0
v2 = -3.0
dt = 0.001  

tplot = [t]
x1plot = [x1]
x2plot = [x2]

while x2 <= x1:
    tp  = t
    x1p = x1
    x2p = x2

    (x1,v1) = euler(x1, v1, t, dt)
    (x2,v2) = euler(x2, v2, t, dt)
    t += dt
    
    tplot.append(t)
    x1plot.append(x1)
    x2plot.append(x2)

plt.plot(tplot, x1plot, label='x1')
plt.plot(tplot, x2plot, label='x2')
plt.xlabel('t')
plt.ylabel('x')
plt.legend()
plt.show()

T  = interp(x1p-x2p, tp, x1-x2, t, 0.0)
X1 = interp(tp, x1p, t, x1, T)
X2 = interp(tp, x2p, t, x2, T)

print('T =', T, '  X1 =', X1, '  X2 =', X2)

# question 2
def target(v2):
    t  = 0.0
    x1 = 0.0
    x2 = 0.0
    dt = 0.001 

    v1 = 2.0 

    while x2 <= x1:
        tp  = t
        x1p = x1
        x2p = x2

        (x1,v1) = euler(x1, v1, t, dt)
        (x2,v2) = euler(x2, v2, t, dt)
        t += dt

    T  = interp(x1p-x2p, tp, x1-x2, t, 0.0)

    return T

def dtarget(v2):
    h = 1e-3
    return (target(v2+h) - target(v2-h)) / (2*h)

k  = 3.0
alpha = 0.01

v2 = 0.
while True:
    v2 = v2 + alpha*dtarget(v2)
    if abs(dtarget(v2)) < 1e-6: break

print('meeting time maximized with v2=', v2)
