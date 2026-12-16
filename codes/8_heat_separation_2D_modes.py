import numpy as np
import matplotlib.pyplot as plt

# Parameters
Lx = 1.0
Ly = 1.0
T = 0.2

# Select modes
modes = [(1, 1), (1, 2), (2, 1),
         (2, 2), (3, 1), (3, 3)]

# Spatial and temporal grids
x = np.linspace(0, Lx, 100)
y = np.linspace(0, Ly, 100)
t = np.linspace(0, T, 200)

X, Y = np.meshgrid(x, y)

# ==========================================
# Figure 1: Temporal decay of modes
# ==========================================

plt.figure(figsize=(9, 5))

for m, k in modes:

    lam = (m*np.pi/Lx)**2 + (k*np.pi/Ly)**2

    amplitude = np.exp(-lam*t)

    plt.plot(t, amplitude, label=f'Mode ({m}, {k})')

plt.xlabel('Time t')
plt.ylabel('Normalized amplitude')
plt.title('Temporal decay of 2D Fourier modes')
plt.legend()
plt.grid(alpha=0.3)


# ==========================================
# Figure 2: Spatial eigenfunctions
# ==========================================

ncols = 3
nrows = int(np.ceil(len(modes)/ncols))

fig = plt.figure(figsize=(5*ncols, 4*nrows))

for i, (m, k) in enumerate(modes):

    lam = (m*np.pi/Lx)**2 + (k*np.pi/Ly)**2

    phi = (np.sin(m*np.pi*X/Lx)
           * np.sin(k*np.pi*Y/Ly))

    ax = fig.add_subplot(
        nrows, ncols, i+1, projection='3d'
    )

    ax.plot_surface(
        X, Y, phi,
        cmap='coolwarm',
        vmin=-1,
        vmax=1,
        edgecolor='none'
    )

    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlim(-1, 1)

    ax.set_title(
        f'Mode ({m}, {k}), eigenvalue = {lam:.2f}'
    )

    ax.view_init(elev=30, azim=45)

plt.tight_layout()
plt.show()