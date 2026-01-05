def forward_method(f, x, h):
    return (f(x+h) - f(x)) / h

def backward_method(f, x, h):
    return (f(x) - f(x-h)) / h

def f1(x):
    return x**2 -2


print("=" * 70)
print("NUMERICAL METHODS - DIFFERENTIATION")
print("=" * 70)

print("\n1. FORWARD DIFFERENCE")
print("-" * 70)
result = forward_method(f1, 2, 0.01)
print(f"Forward difference: {result}")

print("\n1. BACKWARD DIFFERENCE")
print("-" * 70)
result = backward_method(f1, 2, 0.01)
print(f"Forward difference: {result}")




def trapezoidal_rule(f, a, b, n):
    h = (b - a) / n
    sum = 0

    for i in range(1, n):
        sum += f(a+i*h)
    
    integral = (h/2) * (f(a) + 2 * sum + f(b))
    return integral

def simpsons_one_third_rule(f, a, b, n):
    h = (b - a) / n
    oddSum = 0
    evenSum = 0

    for i in range(1, n):
        xi = a + i * h

        if i % 2 == 0:
            evenSum += f(xi)
        else:
            oddSum += f(xi)
    integral = (h/3) * (f(a) + 4 * oddSum + 2 * evenSum + f(b))
    return integral

def simpsons_three_eighth_rule(f, a, b, n):
    h = (b - a) / n
    acc_not_3 = 0
    acc_3 = 0

    for i in range(1, n):
        xi = a + i * h

        if i % 3 != 0:
            acc_not_3 += f(xi)
        else:
            acc_3 += f(xi)

    integral = (3 * h / 8) * (f(a) + 3 * acc_not_3 + 2 * acc_3 + f(b))
    return integral

def f2(x):
    return x**2 + 1


print("=" * 70)
print("NUMERICAL METHODS - INTEGRATION")
print("=" * 70)

print("\n1. TRAPEZOIDAL RULE")
print("-" * 70)
result = trapezoidal_rule(f2, 0, 2, 30)
print(f"Approximate integral: {result}")

print("\n2. SIMPSON'S 1/3 RULE")
print("-" * 70)
result = simpsons_one_third_rule(f2, 0, 2, 6)
print(f"Approximate integral: {result}")

print("\n3. SIMPSON'S 3/8 RULE")
print("-" * 70)
result = simpsons_three_eighth_rule(f2, 0, 2, 6)
print(f"Approximate integral: {result}")