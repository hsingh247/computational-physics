def implicit_euler(x, v, t, dt, alpha=0.01, tol=1e-6):   # Backward
    def h(x, x_new, v, v_new, dt):
        R_x = x_new - x - v_new*dt
        R_v = v_new - v - acc(x_new, v_new)*dt
        return np.array([R_x, R_v])

    def dh(x, x_new, v, v_new, dt):
        R_x, R_v = h(x, x_new, v, v_new, dt)
        dR_dx = 2*R_x - 2*R_v*dt*dacc_dx(x_new, v_new)
        dR_dv = 2*R_v - 2*R_x*dt
        return np.array([dR_dx, dR_dv])
    
    x_new = x #current value is guess
    v_new = v #current value is guess
    z = np.array([x_new, v_new])
    while True:
        z -= alpha*dh(x, x_new, v, v_new, dt) # (root finding; gradient descent)
        x_new, v_new = z
        if np.linalg.norm(h(x, x_new, v, v_new, dt)) < tol: break # Option 1. When function equals 0 
        # Option 2. sqrt() 
        # Option 3. find max error in interval and should be less than tolderance [Rxi, Rvi] < tol
    t += dt
    x, v = z
    return x, v, t

def find_period_implicit(theta, v, t, dt):
    while True:
        prev_theta, prev_t = theta, t
        theta, v, t = implicit_euler(theta, v, t, dt)

        if prev_theta < 0 and theta >= 0:  # if previous theta is below axis and current theta is above axis, apply interpolation
            T = interp(prev_theta, prev_t, theta, t, 0.0)  # same as part a
            return T

    return None