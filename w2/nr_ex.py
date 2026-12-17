import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return np.sin(x**2 - 3)

def dfunc(x):
    return 2*x*np.cos(x**2 - 3)


def nr(func, dfunc, x, tol=1e-6, maxsteps=10):
    xs = [x]
    fs = [func(x)]

    nsteps = 0

    while nsteps < maxsteps:
        fx = func(x)
        dfx = dfunc(x)

        if abs(dfx) < 1e-12:
            print("Derivative too small.")
            break

        xnew = x - fx / dfx

        xs.append(xnew)
        fs.append(func(xnew))

        x = xnew
        nsteps += 1

        if abs(func(x)) < tol:
            break

    return x, nsteps, xs, fs


root, nsteps, xs, fs = nr(func, dfunc, 1.29)

print("root:", root, "steps:", nsteps, "sqrt(3):", np.sqrt(3))


# ---------------- PLOT ----------------

xplot = np.linspace(0, 3, 400)
yplot = func(xplot)

plt.figure(figsize=(8, 5))
plt.plot(xplot, yplot, label="f(x) = sin(x² - 3)")
plt.axhline(0, color='black', linewidth=1)

# iteration points
plt.scatter(xs, fs, color='red', zorder=3)

# tangent lines for each iteration
for i in range(len(xs) - 1):
    x_i = xs[i]
    f_i = func(x_i)
    df_i = dfunc(x_i)

    # tangent line: y = f(x_i) + f'(x_i)(x - x_i)
    xt = np.linspace(x_i - 0.5, x_i + 0.5, 50)
    yt = f_i + df_i * (xt - x_i)

    plt.plot(xt, yt, '--', alpha=0.6)

    # show root projection of tangent step
    plt.scatter(xs[i+1], 0, color='green')

plt.title("Newton-Raphson Method Iterations")
plt.legend()
plt.grid(True)
plt.show()