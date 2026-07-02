#secent method implementation in python
import math
function = input("Enter the function: ")
def f(x):
    return eval(function)
x0 = float(input("Enter initial guess x0: "))
x1 = float(input("Enter second guess x1: "))
tol = float(input("Enter tolerance: "))
max_iter = int(input("Enter maximum iterations: "))
print("\nIter\tx0\t\tx1\t\tx2\t\tf(x2)")
for i in range(1, max_iter+1):
    if f(x1) - f(x0) == 0:
        print("deivision by zero error.")
        break
    x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))#secent method formula
    print(i, "\t", round(x0, 6), "\t", round(x1, 6), "\t", round(x2, 6), "\t", round(f(x2), 6))
    if abs(f(x2)) < tol:
        print("\nRoot = ", round(x2, 6))
        break
    x0 = x1
    x1 = x2
else:
    print("\nRoot after ", max_iter, " iterations: ", round(x2, 6))