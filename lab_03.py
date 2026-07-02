import math

function = input("Enter the function: ")

def f(x):
    return eval(function)

a = float(input("Enter value of A: "))
b = float(input("Enter value of B: "))
tol = float(input("Enter tolerance: "))

if f(a) * f(b) >= 0:
    print("Invalid interval, root not guaranteed")
else:
    step = 1
    print("\nStep\tA\t\tB\t\tC\t\tf(C)")

    while abs(b - a) > tol:
        c = (a + b) / 2

        print(step, "\t",
              format(a, ".6f"), "\t",
              format(b, ".6f"), "\t",
              format(c, ".6f"), "\t",
              format(f(c), ".6f"))

        if f(c) == 0:
            break
        elif f(c) * f(a) < 0:
            b = c
        else:
            a = c

        step += 1

    print("----------------------------------")
    print("Approximate root is:", format(c, ".6f"))
    print("Number of iterations =", step)