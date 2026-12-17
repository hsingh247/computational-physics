import numpy as np
import matplotlib.pyplot as plt

def W(N,K): #k in input samples, N in output samples
    W = np.zeros((N,K), dtype=complex)
    for n in range(N):
        for k in range(K):
            W[n,k] = np.exp(-2j * np.pi * k * n / N)
    return W

def dft(h, N): #h is input signal, N is output samples
    H = np.dot(W(N,len(h)), np.reshape(h, (len(h), 1)))
    return H.flatten()

def W_inv(K,N): #N in input samples, k in output samples
    W = np.zeros((K,N), dtype=complex)
    for n in range(N):
        for k in range(K):
            W[k,n] = np.exp(2j * np.pi * k * n / N)
    return W/N

def idft(H, K): #H is input signal, K is output samples
    h = np.dot(W_inv(K,len(H)), np.reshape(H, (len(H), 1)))  # reshapes H from a row vector to a column vector
    return h.flatten()

def normal(x, mu, sigma):
    return np.exp(-0.5 * ((x - mu) / sigma)**2)

if __name__ == "__main__":
    a = 1
    k = 100
    t = np.linspace(-5, 5, k)
    h = normal(t, 0, a)

    N = 100
    dt = t[1] - t[0]

    H_dft = dft(h, N)
    H_approx = np.roll(H_dft, -N//2)*dt

    H_idft = idft(H_dft, k)

    fn = np.arange(-N//2, N//2) / (N * dt) 
    wn = 2 * np.pi * fn

    H_analytic = np.sqrt(2*np.pi*a**2.)*normal(a*wn, 0, a)

    plt.figure()
    plt.subplot(2, 1, 1)
    plt.plot(t, h, label='original')
    plt.plot(fn, np.abs(H_idft), '--', label="DFT+IDFT")
    plt.xlabel("t")
    plt.ylabel("h(t)")
    plt.legend()

    plt.subplot(2,1,2)
    plt.plot(fn, np.abs(H_approx), label="DFT (approx FT)")
    plt.plot(fn, np.abs(H_analytic), '--', label="Analytic")
    plt.xlabel("ω")
    plt.ylabel("|H(ω)|")
    plt.legend()
    plt.show()
