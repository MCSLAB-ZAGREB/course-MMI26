import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
Lx = 1.0
Ly = 1.0

Nx = 41
Ny = 41

r = 0.2
T = 0.2

# Spatial discretization
x = np.linspace(0, Lx, Nx)
y = np.linspace(0, Ly, Ny)

hx = Lx / (Nx-1)
hy = Ly / (Ny-1)

X, Y = np.meshgrid(x, y, indexing='ij')

# Temporal discretization
dt = r*min(hx, hy)**2

n_steps = int(np.ceil(T/dt))
dt = T/n_steps

rx = dt/hx**2
ry = dt/hy**2

times = np.linspace(0, T, n_steps+1)

# Check stability
if rx + ry > 0.5:
    print('Warning: unstable scheme')

# Initial condition
U0 = X*(Lx-X)*Y*(Ly-Y)
U = U0.copy()

history = [U.copy()]


# ==========================================
# Explicit finite-difference method
# ==========================================

for n in range(n_steps):

    U_old = U.copy()

    for i in range(1, Nx-1):
        for j in range(1, Ny-1):

            U[i, j] = (
                (1-2*rx-2*ry)*U_old[i, j]
                + rx*(U_old[i-1, j] + U_old[i+1, j])
                + ry*(U_old[i, j-1] + U_old[i, j+1])
            )

    history.append(U.copy())

history = np.array(history)


# ==========================================
# Animation
# ==========================================

fig, ax = plt.subplots(figsize=(7, 6))

im = ax.imshow(
    U0.T,
    extent=[0, Lx, 0, Ly],
    origin='lower',
    cmap='hot',
    vmin=0,
    vmax=np.max(U0),
    interpolation='bilinear'
)

fig.colorbar(im, ax=ax, label='Temperature')

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_aspect('equal')


def update(n):

    im.set_data(history[n].T)

    ax.set_title(f'2D heat equation: t = {times[n]:.5f}')

    return im,


ani = FuncAnimation(
    fig,
    update,
    frames=range(0, n_steps+1, 10),
    interval=50,
    repeat=True
)

# ==========================================
# 3D surface animation
# ==========================================

fig3d = plt.figure(figsize=(9, 7))
ax3d = fig3d.add_subplot(111, projection='3d')

def update3d(n):

    ax3d.clear()

    ax3d.plot_surface(
        X, Y, history[n],
        cmap='hot',
        vmin=0,
        vmax=np.max(U0),
        edgecolor='none'
    )

    ax3d.set_xlim(0, Lx)
    ax3d.set_ylim(0, Ly)
    ax3d.set_zlim(0, 1.1*np.max(U0))

    ax3d.set_xlabel('x')
    ax3d.set_ylabel('y')
    ax3d.set_zlabel('Temperature')

    ax3d.set_title(f'2D heat equation: t = {times[n]:.5f}')

    ax3d.view_init(elev=30, azim=45)


ani3d = FuncAnimation(
    fig3d,
    update3d,
    frames=range(0, n_steps+1, 10),
    interval=50,
    repeat=True
)


plt.show()