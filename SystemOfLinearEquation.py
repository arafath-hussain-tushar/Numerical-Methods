def isStrictlyDiagonallyDominant(A):

    n = len(A)
    dominant = True

    for i in range(n):
        sum = 0
        for j in range(n):
            if i != j:
                sum += abs(A[i][j])

        if abs(A[i][i]) <= sum:
            dominant = False

    return dominant

def jacobiMethod(A, b, x0, tol = 1e-3, iterations = 200):
    if isStrictlyDiagonallyDominant(A):
        print("Answer will converge")
    else:
        print("Answer may not converge")
    
    n = len(A)

    if x0 is None:
        x = [0.0] * n
    else:
        x = x0.copy()
    
    x_new = [0.0] * n
    iter = 0

    for k in range(iterations):
        for i in range(n):
            p = 0
            for j in range(n):
                if i != j:
                    p += A[i][j] * x[j]
            x_new[i] = (b[i] - p) / A[i][i]

        convergence = True
        for i in range(n):
            if abs(x_new[i] - x[i]) > tol:
                convergence = False
                break

        x = x_new.copy()
        iter += 1

        if convergence:
            break

    return x, iter




def gaussSeideMethod(A, b, x0, tol = 1e-3, iterations = 200):
    if isStrictlyDiagonallyDominant(A):
        print("Answer will converge")
    else:
        print("Answer may not converge")
    
    n = len(A)

    if x0 is None:
        x = [0.0] * n
    else:
        x = x0.copy()
    
    iter = 0

    for k in range(iterations):
        x_old = x.copy()
        for i in range(n):
            p = 0
            for j in range(i):
                p += A[i][j] * x[j]

            for j in range(i+1, n):
                p += A[i][j] * x_old[j]

            new_value = (b[i] - p) / A[i][i]
            x[i] = new_value
        
        convergence = True

        for i in range(n):
            if abs(x[i] - x_old[i]) > tol:
                convergence = False
                break
        
        iter += 1
        if convergence:
            break

    return x, iter




A = [[10,1,1],
     [1,10,1],
     [1,1,10]
    ]
b = [12, 12, 12]
x0 = [0, 0, 0]

print("=" * 70)
print("System Of Linear Equation")
print("=" * 70)

print("\n1. JACOBI METHOD")
print("-" * 70)
x, iter = jacobiMethod(A, b, x0)
print(f"Solutions: {x}")
print(f"Iterations: {iter}")

print("\n2. GAUSS-SEIDEL METHOD")
print("-" * 70)
x, iter = gaussSeideMethod(A, b, x0)
print(f"Solutions: {x}")
print(f"Iterations: {iter}")