import numpy as np
import matplotlib.pyplot as plt

# Parameters
L = 1.0
T = 0.2
M = 5          # Number of modes

x = np.linspace(0, L, 500)
t = np.linspace(0, T, 200)

# ==========================================
# Figure 1: Temporal decay of modes
# ==========================================

plt.figure(figsize=(9, 5))

for m in range(1, M+1):

    lam = (m*np.pi/L)**2
    amplitude = np.exp(-lam*t)

    plt.plot(t, amplitude, label=f'Mode {m}')

plt.xlabel('Time t')
plt.ylabel('Normalized amplitude')
plt.title('Temporal decay of Fourier modes')
plt.legend()
plt.grid(alpha=0.3)


# ==========================================
# Figure 2: Spatial eigenfunctions
# ==========================================

plt.figure(figsize=(9, 5))

for m in range(1, M+1):

    phi = np.sin(m*np.pi*x/L)

    plt.plot(x, phi, label=f'Mode {m}')

plt.xlabel('Position x')
plt.ylabel('Eigenfunction')
plt.title('Eigenfunctions of the Dirichlet Laplacian')
plt.legend()
plt.grid(alpha=0.3)

plt.show()