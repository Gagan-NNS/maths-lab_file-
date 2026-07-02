import numpy as np
#input grid size 
m=int(input("Enter the number of rows:"))
n=int(input("Enter the number of columns:"))
u=np.zeros((m,n))
print("\nEnter boundary values:")
#top boundary
for j in range(n):
    u[0][j]=float(input(f"top[{j}]="))
#bottom boundary
for j in range(n):
    u[m-1][j]=float(input(f"bottom[{j}]="))
#left boundary
for i in range(1,m-1):
    u[i][0]=float(input(f"left[{i}]="))
#right boundary
for j in range(1,n-1):
    u[j][n-1]=float(input(f"right[{j}]="))
iterations=int(input("\nEnter the number of iterations:"))
#gauss-seidel iteration
for k in range(iterations):
    for i in range(1,m-1):
        for j in range(1,n-1):
            u[i][j]=0.25*(u[i+1][j]+u[i-1][j]+u[i][j+1]+u[i][j-1])
print("\nThe solution matrix :")
print(u)            