# Implicitna numerička shema za jednadžbu provođenja topline u 1D

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
N = 21
r = 0.5
n_steps = 50

# Initial condition
U0 = np.zeros(N)
U0[N // 2] = 1.0

U = U0.copy()

# Construct the system matrix
A = np.zeros((N-2, N-2))

for i in range(N-2):
    A[i, i] = 1 + 2*r

    if i > 0:
        A[i, i-1] = -r

    if i < N-3:
        A[i, i+1] = -r

# Store the numerical solution at every time step
history = [U.copy()]

# Implicit scheme
for n in range(n_steps):

    U[1:-1] = np.linalg.solve(A, U[1:-1])

    history.append(U.copy())

# Create figure
fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(U0, '--', color='gray', label='Initial condition')

line, = ax.plot(U0, 'o-', color='royalblue', label='Numerical solution')

ax.set_xlim(0, N-1)
ax.set_ylim(-0.2, 1.2)
ax.set_xticks(range(N))
ax.set_xlabel('Spatial node i')
ax.set_ylabel('Temperature')
ax.legend()
ax.grid(alpha=0.3)

# Update the solution at each time step
def update(n):
    line.set_ydata(history[n])
    ax.set_title(f'Implicit scheme: n = {n}, r = {r}')
    return line,

# Create animation
ani = FuncAnimation(
    fig,
    update,
    frames=n_steps+1,
    interval=300,
    repeat=True
)

plt.show()