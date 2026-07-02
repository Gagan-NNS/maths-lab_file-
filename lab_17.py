import numpy as np
import matplotlib.pyplot as plt

# Differential equation
def f(t, T):
    return -0.15 * (T - 25)

# User Inputs
t0 = float(input("Enter initial time: "))
T0 = float(input("Enter initial temperature (°C): "))
h = float(input("Enter step size: "))
tn = float(input("Enter final time: "))

# Time values
t = np.arange(t0, tn + h, h)


# Modified Euler Method 

T_mem = [T0]

for i in range(len(t) - 1):
    Ti = T_mem[-1]

    predictor = Ti + h * f(t[i], Ti)
    corrector = Ti + (h / 2) * (f(t[i], Ti) + f(t[i + 1], predictor))

    T_mem.append(corrector)


# Runge-Kutta 4th Order Method
T_rk4 = [T0]

for i in range(len(t) - 1):
    Ti = T_rk4[-1]

    k1 = h * f(t[i], Ti)
    k2 = h * f(t[i] + h/2, Ti + k1/2)
    k3 = h * f(t[i] + h/2, Ti + k2/2)
    k4 = h * f(t[i] + h, Ti + k3)

    Ti_next = Ti + (k1 + 2*k2 + 2*k3 + k4) / 6

    T_rk4.append(Ti_next)

# Display Results

print("\nComparison of Modified Euler Method and RK4")
print("Time\tMEM (°C)\tRK4 (°C)")

for i in range(len(t)):
    print(f"{t[i]:.1f}\t{T_mem[i]:.4f}\t\t{T_rk4[i]:.4f}")

# Plot Graph

plt.figure(figsize=(8,5))

plt.plot(t, T_mem, marker='o', label='Modified Euler Method')
plt.plot(t, T_rk4, marker='s', label='Runge-Kutta 4th Order')

plt.title("Newton's Law of Cooling")
plt.xlabel("Time (minutes)")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.legend()

plt.show()