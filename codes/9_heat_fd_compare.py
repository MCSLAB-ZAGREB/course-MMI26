# Usporedba eksplicitne i implicitne numeričke sheme za jednadžbu provođenja u 1D

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Parameters
N = 21
r = 0.1
n_steps = 50

# Initial condition
U0 = np.zeros(N)
U0[N // 2] = 1.0

U_exp = U0.copy()
U_imp = U0.copy()

# Construct the implicit system matrix
A = np.zeros((N-2, N-2))

for i in range(N-2):
    A[i, i] = 1 + 2*r

    if i > 0:
        A[i, i-1] = -r

    if i < N-3:
        A[i, i+1] = -r

# Store solutions
history_exp = [U_exp.copy()]
history_imp = [U_imp.copy()]

# Time evolution
for n in range(n_steps):

    # Explicit scheme (FTCS)
    U_old = U_exp.copy()

    for i in range(1, N-1):
        U_exp[i] = (r*U_old[i-1]
                    + (1-2*r)*U_old[i]
                    + r*U_old[i+1])

    # Implicit scheme (BTCS)
    U_imp[1:-1] = np.linalg.solve(A, U_imp[1:-1])

    # Store solutions
    history_exp.append(U_exp.copy())
    history_imp.append(U_imp.copy())

# Create figure
fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(U0, '--', color='gray', label='Initial condition')

line_exp, = ax.plot(U0, 'o-', color='royalblue', label='Explicit scheme')

line_imp, = ax.plot(U0, 's-', color='darkorange', label='Implicit scheme')

ax.set_xlim(0, N-1)
ax.set_ylim(-0.2, 1.2)
ax.set_xticks(range(N))
ax.set_xlabel('Spatial node i')
ax.set_ylabel('Temperature')
ax.legend()
ax.grid(alpha=0.3)

# Update both solutions at each time step
def update(n):
    line_exp.set_ydata(history_exp[n])
    line_imp.set_ydata(history_imp[n])

    ax.set_title(f'Explicit vs. implicit: n = {n}, r = {r}')

    return line_exp, line_imp

# Create animation
ani = FuncAnimation(
    fig,
    update,
    frames=n_steps+1,
    interval=300,
    repeat=True
)

plt.show()