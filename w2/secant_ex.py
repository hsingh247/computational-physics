import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return np.sin(x**2 - 3)

def secant(func, x1, x2, tol=1e-6, maxsteps=10):
    nsteps = 0
    xs = [x1, x2]   # store iterates
    fs = [func(x1), func(x2)]

    while abs(func(x2)) > tol:
        f1, f2 = func(x1), func(x2)

        xsec = x1 - f1 * (x2 - x1) / (f2 - f1)
        print(x1, x2, xsec)
        x1, x2 = x2, xsec

        xs.append(x2)
        fs.append(func(x2))

        nsteps += 1
        if nsteps >= maxsteps:
            print(f'No convergence in secant after {nsteps} steps.')
            break

    return xsec, nsteps, xs, fs

print("1, 2\n")
root, steps, xs, fs = secant(func, 1, 2)

print("root:", root, "steps:", steps, "sqrt(3):", np.sqrt(3))


# ---------------- PLOTTING ----------------

x = np.linspace(0, 3, 400)
y = func(x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label="f(x) = sin(x^2 - 3)")
plt.axhline(0, color='black', linewidth=1)

# plot iteration points
plt.scatter(xs, fs, color='red', zorder=3, label="secant iterates")

# connect iteration points to show path
plt.plot(xs, fs, '--', color='red', alpha=0.6)

# highlight root
plt.scatter([root], [0], color='green', zorder=5, label="approx root")

plt.title("Secant Method Iterations")
plt.legend()
plt.grid(True)
plt.show()