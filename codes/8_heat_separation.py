# Rješenje metodom separacije varijabli

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
L = 1.0
M = 10               # Fourier series truncation
T = 0.3             # Final time
n_steps = 200

# Spatial and temporal grids
x = np.linspace(0, L, 500)
times = np.linspace(0, T, n_steps+1)

# Initial condition
U0 = x*(L-x)

# Truncated Fourier series
def solution(x, t, M):

    u = np.zeros_like(x)

    for m in range(1, M+1, 2):
        b = 8*L**2 / (m*np.pi)**3
        u += b * np.exp(-(m*np.pi/L)**2*t) * np.sin(m*np.pi*x/L)
    return u

# Create figure
fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(x, U0, '--', color='gray', label='Initial condition')

line, = ax.plot(x, solution(x, 0, M), color='royalblue', label='Fourier solution')

ax.set_xlim(0, L)
ax.set_ylim(0, 1.1*np.max(U0))
ax.set_xlabel('Position x')
ax.set_ylabel('Temperature')
ax.legend()
ax.grid(alpha=0.3)

# Update animation
def update(n):

    t = times[n]
    u = solution(x, t, M)

    line.set_ydata(u)
    ax.set_title(f'Separation of variables: t = {t:.4f}, M = {M}')

    return line,

# Create animation
ani = FuncAnimation(
    fig,
    update,
    frames=n_steps+1,
    interval=50,
    repeat=True
)

plt.show()