import numpy as np

#------exponential fit-----
def exp_fit(x, y):
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)

    if np.any(y <= 0):
        print("Error: all y values must be positive for exponential fit.")
        return

    Y = np.log(y)

    n = len(x)
    sx = np.sum(x)
    sy = np.sum(Y)
    sxx = np.sum(x**2)
    sxy = np.sum(x * Y)

    b = (n*sxy - sx*sy) / (n*sxx - sx**2)
    A = (sy - b*sx) / n
    a = np.exp(A)

    print("Exponential fit: y = a * e^(b*x)")
    print("a =", a)
    print("b =", b)


#------Geometric fit-----
def geo_fit(x, y):
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=float)

    if np.any(x <= 0) or np.any(y <= 0):
        print("Error: all x and y values must be positive for geometric fit.")
        return

    X = np.log(x)
    Y = np.log(y)

    n = len(X)
    sx = np.sum(X)
    sy = np.sum(Y)
    sxx = np.sum(X**2)
    sxy = np.sum(X * Y)

    b = (n*sxy - sx*sy) / (n*sxx - sx**2)
    A = (sy - b*sx) / n
    a = np.exp(A)

    print("Geometric fit: y = a * x^b")
    print("a =", a)
    print("b =", b)


#------input-----
n = int(input("Enter number of data points: "))
x = list(map(float, input("Enter x values separated by space: ").split()))
y = list(map(float, input("Enter y values separated by space: ").split()))

if len(x) != n or len(y) != n:
    print("Error: number of inputs does not match n.")
else:
    exp_fit(x, y)
    geo_fit(x, y)