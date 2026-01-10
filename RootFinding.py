def bisectionMethod(f, a, b, tol = 1e-6, iterations = 100):
    if f(a) * f(b) >= 0:
        print("f(a) and f(b) should have different signs")
        return
    
    iter = 0
    c = None
    prev_c = None

    for i in range(iterations):
        iter += 1
        c = (a+b)/2

        if c == prev_c or abs(f(c)) < tol:
            break
        prev_c = c

        if f(a) * f(c) >= 0:
            a = c
        else:
            b = c
    return c, iter




def falsePositionMethod(f, a, b, tol = 1e-6, iterations=100):
    if f(a) * f(b) >= 0:
        print("f(a) and f(b) should have different signs")
        return
    
    iter = 0
    c = None
    prev_c = None

    for i in range(iterations):
        iter += 1
        c = b - f(b) * ((b - a) / (f(b) - f(a)))

        if c == prev_c or abs(f(c)) < tol:
            break

        prev_c = c

        if f(a) * f(c) >= 0:
            a = c
        else:
            b = c
        
    return c, iter




def secantMethod(f, a, b, tol = 1e-6, iterations = 100):
    iter = 0
    c = None
    prev_c = None

    for i in range(iterations):
        iter += 1
        c = b - f(b) * ((b - a) / (f(b) - f(a)))

        if c == prev_c or abs(f(c)) < tol:
            break

        prev_c = c
        a, b = b, c

    return c, iter




def newtonRaphsonMethod(f, df, a, tol = 1e-6, iterations = 100):
    if df(a) == 0:
        print("Derivative Zero")
        return None, 0
    
    iter = 0
    c = None
    prev_c = None

    for i in range(iterations):
        iter += 1
        c = a - f(a) / df(a)

        if c == prev_c or abs(f(c)) < tol:
            break

        prev_c = c
        a = c

    return c, iter




def f(x):
    return x**2 - 4
def df(x):
    return 2 * x




print("=" * 70)
print("ROOT FINDING METHODS - COMPARISON")
print("=" * 70)

# Bisection Method
print("\n1. BISECTION METHOD (Bracketed)")
print("-" * 70)
r, i = bisectionMethod(f, 0, 3)
print(f"Root: {r}")
print(f"Iterations: {i}")

# False Position Method
print("\n2. FALSE POSITION METHOD (Bracketed)")
print("-" * 70)
r, i = falsePositionMethod(f, 0, 3)
print(f"Root: {r}")
print(f"Iterations: {i}")

# Secant Method
print("\n3. SECANT METHOD (Open)")
print("-" * 70)
r, i = secantMethod(f, 0, 3)
print(f"Root: {r}")
print(f"Iterations: {i}")

# Newton-Raphson Method
print("\n4. NEWTON-RAPHSON METHOD (Open)")
print("-" * 70)
r, i = newtonRaphsonMethod(f, df, 0)
print(f"Root: {r}")
print(f"Iterations: {i}")