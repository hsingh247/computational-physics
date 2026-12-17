## Fourier Analysis

# Fourier Series

1. f(x+h) = f(x) + h*f'(x) + (1/2!)*h^2*f''(x)  # Taylor Series
 
2. g(x) = (sum(c_n*e^(i*n*pi*x/L), -inf, inf))   # Fourier Series

    where c_n = (1/2L)*int(g(t)*e^(-i*n*pi*t)/L, L, L, dt)

Substitute 2 in 1

g(x) = (sum((1/2*pi)*(int(g(t)*e^(-i*n*pi*t)/L)*e^(i*n*pi*x/L), -L, L, dt)), -inf, inf)_
     = (int(g(t)*(1/2L)*(sum(e^(i*n*pi*(x-t)/L)))))

set 
    omega_change = pi/L
    wn = n*omega_change

= 
