import numpy as np
#input data
n=int(input("Enter the number of intervals in x-direction:"))
m=int(input("Enter the number of time levels required:"))

#create a solution table
u=np.zeros((m+1,n+1))

#initial displacement
print("\nEnter initial values u(x,0)")
for i in range(n+1):
    u[0][i]=float(input(f"u{i},0]="))
#boundary conditions
for j in range(m+1):
    u[j][0]=0
    u[j][n]=0

#compute second time level
for i in range(1,n):
    u[1][i]=0.5*(u[0][i-1]+u[0][i+1])
#compute remaining time levels
for j in range(1,m):
    for i in range(1,n):
        u[j+1][i]=u[j][i-1]+u[j][i+1]-u[j-1][i]

#display the results
print("\nThe solution table is:")
for j in range(m+1):
    print(f"t{j}:", end=" ")
    for i in range(n+1):
        print(f"{u[j][i]:8.2f}", end=" ")
    print()