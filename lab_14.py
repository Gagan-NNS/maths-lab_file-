import numpy as np

L = float(input("length of rod(L):"))
T = float(input("total time(T):"))
alpha = float(input("thermal diffusivity(alpha):"))
nx = int(input("number of spatial intervals(nx):"))
nt = int(input("number of time steps(nt):"))

dx = L / nx
dt = T / nt

r = alpha * dt / (dx**2)
print("r =", r)
if r > 0.5:
    print("Warning: r should be less than or equal to 0.5 for stability.")
else:
    print("stability condition is satisfied.")

# grid points
x = np.linspace(0, L, nx+1)

# initial temperature condition
u = np.zeros(nx+1)
print("\nEnter initial temperatures:")
for i in range(nx+1):
    u[i] = float(input(f"u({x[i]:.2f})="))

u_new = u.copy()

# time iteration
for n in range(nt):
    for i in range(1, nx):
        u_new[i] = u[i] + r * (u[i+1] - 2*u[i] + u[i-1])
    
    u_new[0] = 0
    u_new[nx] = u[nx]
    u = u_new.copy()

# output
print("\nTemperature distribution after", T, "seconds:")

for i in range(nx+1):
    print(f"x={x[i]:.2f}, u={u[i]:.4f}")