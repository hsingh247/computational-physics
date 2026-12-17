import numpy as np
import matplotlib.pyplot as plt

def acc(theta, k=4.0):
    return -k * np.sin(theta)

def simple(x, v, t, dt):
    a = acc(x)
    x += v*dt + 0.5*a*dt*dt
    v += a*dt
    t += dt
    return x, v, t

def find_period(v0, dt=0.001, t_max=500.0):
    theta, v, t = 0.0, v0, 0.0
    crossed_negative = False

    while t < t_max:
        prev_theta, prev_t = theta, t
        theta, v, t = simple(theta, v, t, dt)

        if theta < 0:
            crossed_negative = True

        if crossed_negative and prev_theta < 0 and theta >= 0:
            # interpolate to find exact crossing time = period
            T = prev_t + (0.0 - prev_theta) * (t - prev_t) / (theta - prev_theta)
            return T

    return None  # pendulum rotates over the top, no period

# --- compute periods ---
v0_values = [0.25, 0.5, 1.0, 2.0, 3.0, 3.5, 3.8, 3.9]

periods = []
for v0 in v0_values:
    T = find_period(v0)
    periods.append(T)
    print(f"v0 = {v0:.2f}  ->  T = {T}")

# --- estimate v_crit by scanning finely ---
v_scan = np.linspace(0.1, 3.99, 300)
T_scan = [find_period(v0) for v0 in v_scan]

# keep only finite results
v_finite = [v for v, T in zip(v_scan, T_scan) if T is not None]
T_finite = [T for T in T_scan if T is not None]

v_crit = v_finite[np.argmax(T_finite)]
print(f"\nv_crit ≈ {v_crit:.3f}")

# --- plot ---
plt.plot(v_finite, T_finite, color='steelblue')
plt.scatter(v0_values, [T for T in periods if T is not None], color='red', zorder=5, label='requested v0')
plt.axvline(v_crit, color='orange', linestyle='--', label=f'v_crit ≈ {v_crit:.2f}')
plt.xlabel('v0')
plt.ylabel('Period T')
plt.title('Period vs initial velocity')
plt.legend()
plt.grid(True)
plt.show()