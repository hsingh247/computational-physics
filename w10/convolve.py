import numpy as np
import matplotlib.pyplot as plt
import scipy 

def W(N,K): #k in input samples, N in output samples
    W = np.zeros((N,K), dtype=complex)
    for n in range(N):
        for k in range(K):
            W[n,k] = np.exp(-2j * np.pi * k * n / N)
    return W

def dft(h, N): #h is input signal, N is output samples
    H = np.dot( W(N,len(h)), np.reshape(h, (len(h), 1)))
    return H.flatten()

def W_inv(K,N): #N in input samples, k in output samples
    W = np.zeros((K,N), dtype=complex)
    for n in range(N):
        for k in range(K):
            W[k,n] = np.exp(2j * np.pi * k * n / N)
    W = W/N
    return W

def idft(H, K): #H is input signal, K is output samples
    h = np.dot( W_inv(K,len(H)), np.reshape(H, (len(H), 1)))
    return h.flatten()
            
def normal(x, mu, sigma):
    return np.exp(-0.5 * ((x - mu) / sigma)**2)

if __name__ == "__main__":
    a = 1
    N = k = 100
    t = np.linspace(-5, 5, k)
    h = np.where(np.abs(t) < a, 1, 0)               # Boxcar
    g = normal(t, 0, a)                             # Normal Distribution

    dt = t[1] - t[0]

    H_dft = dft(h, N)
    G_dft = dft(g, N)
    conv_dft = H_dft * G_dft

    conv_idft = idft(conv_dft, k)
    conv_idft = np.roll(conv_idft, -k//2)*dt   #shift the convolution result to be centered at zero, and multiply by dt for the integration approximation

    conv_analytic = np.sqrt(np.pi/2)/a*(scipy.special.erf((t+a)/np.sqrt(2*a**2)) - scipy.special.erf((t-a)/np.sqrt(2*a**2)))

    plt.figure()
    plt.plot(conv_idft, label="IDFT (approx inverse FT)")
    plt.plot(conv_analytic, '--', label="Analytic")
    plt.legend()
    plt.show()


