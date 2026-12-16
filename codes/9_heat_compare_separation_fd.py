# Usporedba rješenja dobivenog separacijom varijabli i numeričkog rješenja metodom
# konačnih razlika s Fourierovim rješenjem kao referentnim rješenjem.

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
L = 1.0
M = 2               # Fourier approximation
M_ref = 1000        # Reference Fourier solution
N = 21              # Number of FD nodes
r = 0.2
T = 0.3             # Final time

# Spatial and temporal discretization
x = np.linspace(0, L, N)
x_fine = np.linspace(0, L, 500)

h = L / (N-1)
dt = r*h**2

n_steps = int(np.ceil(T/dt))
dt = T/n_steps
r = dt/h**2

times = np.linspace(0, T, n_steps+1)

# Initial condition
U0 = x*(L-x)
U = U0.copy()


# ==========================================
# Fourier solution
# ==========================================

def fourier_solution(x, t, M):

    u = np.zeros_like(x)

    for m in range(1, M+1, 2):

        b = 8*L**2 / (m*np.pi)**3

        u += (b * np.exp(-(m*np.pi/L)**2*t)
              * np.sin(m*np.pi*x/L))

    return u


# ==========================================
# Finite-difference solution
# ==========================================

history_fd = [U.copy()]

for n in range(n_steps):

    U_old = U.copy()

    for i in range(1, N-1):
        U[i] = (r*U_old[i-1] + (1-2*r)*U_old[i] + r*U_old[i+1])

    history_fd.append(U.copy())


# ==========================================
# Compute Fourier and reference solutions
# ==========================================

history_fourier = []
history_ref = []

error_fd = []
error_fourier = []

for n in range(n_steps+1):

    t = times[n]

    U_fourier = fourier_solution(x, t, M)
    U_ref = fourier_solution(x, t, M_ref)

    history_fourier.append(U_fourier)
    history_ref.append(U_ref)

    # Discrete L2 errors
    error_fd.append(np.sqrt(h)*np.linalg.norm(history_fd[n] - U_ref))

    error_fourier.append(np.sqrt(h)*np.linalg.norm(U_fourier - U_ref))

history_fd = np.array(history_fd)
history_fourier = np.array(history_fourier)
history_ref = np.array(history_ref)

error_fd = np.array(error_fd)
error_fourier = np.array(error_fourier)


# ==========================================
# Figure 1: Animation
# ==========================================

fig, ax = plt.subplots(figsize=(12, 8))

ax.plot(x_fine, x_fine*(L-x_fine),
        '--', color='gray',
        label='Initial condition')

line_fd, = ax.plot(
    x, U0, 'o-', color='royalblue',
    label='Finite differences'
)

line_fourier, = ax.plot(
    x_fine, fourier_solution(x_fine, 0, M),
    color='darkorange',
    label=f'Fourier (M = {M})'
)

line_ref, = ax.plot(
    x_fine, fourier_solution(x_fine, 0, M_ref),
    'k:', linewidth=2,
    label='Reference solution'
)

ax.set_xlim(0, L)
ax.set_ylim(0, 1.1*np.max(U0))
ax.set_xlabel('Position x')
ax.set_ylabel('Temperature')
ax.legend()
ax.grid(alpha=0.3)


def update(n):

    t = times[n]

    line_fd.set_ydata(history_fd[n])

    line_fourier.set_ydata(
        fourier_solution(x_fine, t, M)
    )

    line_ref.set_ydata(
        fourier_solution(x_fine, t, M_ref)
    )

    ax.set_title(f't = {t:.5f}, N = {N}, M = {M}')

    return line_fd, line_fourier, line_ref


ani = FuncAnimation(
    fig,
    update,
    frames=range(0, n_steps+1, 5),
    interval=50,
    repeat=True
)


# ==========================================
# Figure 2: Absolute L2 errors
# ==========================================

plt.figure(figsize=(9, 5))

plt.semilogy(times, error_fd,
             color='royalblue',
             label='Finite-difference error')

plt.semilogy(times, error_fourier,
             color='darkorange',
             label='Fourier truncation error')

plt.xlabel('Time t')
plt.ylabel('Absolute L2 error')
plt.title('Comparison against reference solution')
plt.legend()
plt.grid(alpha=0.3, which='both')


# ==========================================
# Figure 3: Relative L2 errors
# ==========================================

norm_ref = np.sqrt(h)*np.linalg.norm(history_ref, axis=1)

relative_fd = error_fd / norm_ref
relative_fourier = error_fourier / norm_ref

plt.figure(figsize=(9, 5))

plt.semilogy(times, relative_fd,
             color='royalblue',
             label='Finite-difference error')

plt.semilogy(times, relative_fourier,
             color='darkorange',
             label='Fourier truncation error')

plt.xlabel('Time t')
plt.ylabel('Relative L2 error')
plt.title('Relative error comparison')
plt.legend()
plt.grid(alpha=0.3, which='both')


# ==========================================
# Error statistics
# ==========================================

print(f'FD maximum error:      {max(error_fd):.6e}')
print(f'Fourier maximum error: {max(error_fourier):.6e}')
print(f'FD final error:        {error_fd[-1]:.6e}')
print(f'Fourier final error:   {error_fourier[-1]:.6e}')

plt.show()