# Numerical Integration
# Trapezoidal Rule, Simpson's 1/3 Rule, Simpson's 3/8 Rule

x = list(map(float, input("Enter x values: ").split()))
y = list(map(float, input("Enter y values: ").split()))

# Number of intervals
n = len(x) - 1

# Check validity
if len(x) != len(y):
    print("Error: Number of x and y values must be the same.")
else:
    # Step size
    h = x[1] - x[0]

    # Check equal spacing
    equal_spacing = True
    for i in range(1, n):
        if abs((x[i + 1] - x[i]) - h) > 1e-6:
            equal_spacing = False
            break

    if not equal_spacing:
        print("Error: x values must be equally spaced.")
    else:
        # Trapezoidal Rule
        trap_sum = y[0] + y[-1]
        for i in range(1, n):
            trap_sum += 2 * y[i]

        trap_result = (h / 2) * trap_sum
        print("Trapezoidal Rule =", trap_result)

        # Simpson's 1/3 Rule
        if n % 2 == 0:
            s13_sum = y[0] + y[-1]

            for i in range(1, n):
                if i % 2 == 0:
                    s13_sum += 2 * y[i]
                else:
                    s13_sum += 4 * y[i]

            s13_result = (h / 3) * s13_sum
            print("Simpson's 1/3 Rule =", s13_result)
        else:
            print("Simpson's 1/3 Rule cannot be applied since n is not even.")

        # Simpson's 3/8 Rule
        if n % 3 == 0:
            s38_sum = y[0] + y[-1]

            for i in range(1, n):
                if i % 3 == 0:
                    s38_sum += 2 * y[i]
                else:
                    s38_sum += 3 * y[i]

            s38_result = (3 * h / 8) * s38_sum
            print("Simpson's 3/8 Rule =", s38_result)
        else:
            print("Simpson's 3/8 Rule cannot be applied since n is not a multiple of 3.")