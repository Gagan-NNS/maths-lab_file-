#fixed point iteration method
import math
g_input = input("Enter the function g(x): ")
def g(x):
    return eval(g_input)
x0 = float(input("Enter initial guess x0: "))
tol = float(input("Enter tolerance: "))
#input maximum number of iterations 
max_iter = int(input("Enter maximum number of iterations: "))
print("\nIteration\tx0\t\tx1\t|x1-x0|")

#fixed point iteration
for i in range(1, max_iter+1):
    x1 = g(x0)
    error=abs(x1 - x0)
    print(f"{i}t\t{x0:.6f}\t{x1:.6f}\t{error:.6f}")
    if error < tol:
        print("\nRoot found: ",x1)
        break
    x0 = x1
else:
    print("\nMethod did not converge within the maximum iterations.")