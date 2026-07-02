#newton raphson method
import math

#input function
function = input("Enter the function f(x): ")
dfunction = input("Enter the derivative f'(x): ")

#Define the function 
def f(x):
    return eval(function)

def df(x):
    return eval(dfunction)

#input initial guess, tolerance and maximum iterations
x0 = float(input("Enter initial guess: "))
tol = float(input("Enter tolerance: "))
max_iter = int(input("enter maximum number of iterations: "))
print("\nIter\tx0\t\tx1\t\tf(x1)")

#newton raphson method
for i in range(1, max_iter+1):
    if df(x0) == 0:
        print("Derivative is zero. method fails.")
        break
    x1 = x0 - f(x0) / df(x0) 
    print(i, "\t", round(x0, 6), "\t", round(x1, 6), "\t", round(f(x1), 6))
    if abs(f(x1)) < tol:
        print("\nRoot = ", round(x1, 6))
        break
    x0 = x1
else:
    print("\nMethod did not converge.")
    