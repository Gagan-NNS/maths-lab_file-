# Finite Difference Method

n = int(input("Enter the number of data points: "))

x = []
y = []

print("Enter x values:")
for i in range(n):
    x.append(float(input(f"x[{i}] = ")))

print("Enter y values:")
for i in range(n):
    y.append(float(input(f"y[{i}] = ")))

h = x[1] - x[0]

print("\nNumerical Differentiation Results")

# Forward Difference
print("\nForward Differences:")
for i in range(n - 1):
    dydx = (y[i + 1] - y[i]) / h
    print(f"f'({x[i]}) = {dydx:.6f}")

# Backward Difference
print("\nBackward Differences:")
for i in range(1, n):
    dydx = (y[i] - y[i - 1]) / h
    print(f"f'({x[i]}) = {dydx:.6f}")

# Central Difference
print("\nCentral Differences:")
for i in range(1, n - 1):
    dydx = (y[i + 1] - y[i - 1]) / (2 * h)
    print(f"f'({x[i]}) = {dydx:.6f}")