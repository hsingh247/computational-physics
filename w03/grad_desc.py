import numpy as np
import matplotlib.pyplot as plt

"""_summary_

    Gradient Descent
    1. REQUIRE COMPUTING DERIVATIVE
    2. LOCAL MINIMUM
    
    vars 
    alpha: step length
        alpha is supposed to change depending on iteration (keeping fixed in this example)
    dfunc(x): derivative of function of x at the nth iteration
    
    Optimization
    - finding places where f'(x) = 0
    """

def f(x):
    return np.sin(x)/x

def fp(x):
    return (x*np.cos(x)-np.sin(x))/x**2

def grad_desc(dfunc, x, alpha=0.01, tol=1e-6): # alpha is fixed in this case
    nsteps = 0
    while True:
        x = x - alpha*dfunc(x) # substraction implies descent (finds minimum) / addition would imply ascent (finds maximum)
        nsteps += 1
        if abs(dfunc(x)) < tol: break # for root finding, better to use abs(func(x)) < tol
    return x, nsteps

if __name__ == "__main__":
    x = 3.
    x, nsteps = grad_desc(fp, x)
    print(x, nsteps)

    plt.figure()
    plt.plot(x, f(x), 'o')
    x = np.linspace(0.1, 10, 100)
    plt.plot(x, f(x)) 
    plt.xlabel('x')
    plt.ylabel('f(x)')  
    plt.show()