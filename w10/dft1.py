import numpy as np
import matplotlib.pyplot as plt

def W(N,K): #k in input samples, N in output samples
    W = np.zeros((N,K), dtype=complex)
    for n in range(N):
        for k in range(K):
            W[n,k] = np.exp(-2j * np.pi * k * n / N)
    return W

def dft(h, N): #h is input signal, N is output samples
    H = np.dot( W(N,len(h)), np.reshape(h, (len(h), 1)))
    return H.flatten()

if __name__ == "__main__":
    a = 1
    k = 100
    x = np.linspace(-5, 5, k)
    h = np.where(np.abs(x) < a, 1, 0)

    plt.figure()
    plt.subplot(2, 1, 1)
    plt.plot(x, h)
    plt.xlabel("x")
    plt.ylabel("h(x)")

    N = 100
    dx = x[1] - x[0]

    H_dft = dft(h, N)
    H_approx = np.roll(H_dft, -N//2)*dx

    fn = np.arange(-N//2, N//2) / (N * dx) 
    wn = 2 * np.pi * fn

    H_analytic = np.zeros(len(wn))
    for i, w in enumerate(wn):
        if w == 0:
            H_analytic[i] = 2 * a # limit
        else:
            H_analytic[i] = 2 * np.sin(w * a) / w

    plt.subplot(2,1,2)
    plt.plot(wn, np.abs(H_approx), label="DFT (approx FT)")
    plt.plot(wn, np.abs(H_analytic), '--', label="Analytic")
    plt.xlabel("ω")
    plt.ylabel("|H(ω)|")
    plt.legend()
    plt.show()

