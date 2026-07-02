# Newton Backward Interpolation Method

n = int(input("Enter number of data points: "))

x = []
y = []

print("Enter x values:")
for i in range(n):
    x.append(float(input()))

print("Enter y values:")
for i in range(n):
    y.append(float(input()))

# Step size
h = x[1] - x[0]

# Backward difference table 
diff = [y.copy()]

for j in range(1, n):
    temp = []
    for i in range(n - j):
        temp.append(diff[j-1][i+1] - diff[j-1][i])
    diff.append(temp)


xp = float(input("Enter value of x to find y: "))

h = x[1] - x[0]
p = (xp - x[n-1]) / h

# Interpolation
yp = y[n-1]
fact = 1
p_term = 1

for i in range(1, n):
    p_term = p_term * (p + i - 1)
    fact = fact * i
    yp = yp + (p_term * diff[i][-1]) / fact

print("Interpolated value =", yp)