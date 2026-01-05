def lagrange(x_list, y_list, x):
    n = len(x_list)
    result = 0

    for i in range(0, n):
        L = 1
        for j in range(0, n):

            if i != j:
                L *= (x - x_list[j]) / (x_list[i] - x_list[j])

        result += y_list[i] * L
    return result

print("=" * 70)
print("Interpolation")
print("=" * 70)

print("\n1. Lagrange Interpolation Method")
print("-" * 70)

x_list = [2, 7, 10, 12]
y_list = [4, 49, 100, 144]

print(f"Given data points:")
for i in range(len(x_list)):
    print(f"  ({x_list[i]}, {y_list[i]})")

x = 5

y = lagrange(x_list, y_list, x)

print(f"\nResult: P({x}) = {y}")




def newtonDividedDifference(x_list, y_list, x):
    n = len(x_list) - 1
    f = []

    for i in range(n + 1):
        f.append([0.0] * (n + 1))
    
    for i in range(n + 1):
        f[i][0] = y_list[i]

    for j in range(1, n + 1):
        for i in range(n - j + 1):
            numerator = f[i + 1][j - 1] - f[i][j - 1]
            denominator = x_list[i + j] - x_list[i]

            f[i][j] = numerator / denominator

    print("\nDivided Difference Table:")
    print("-" * 70)
    for i in f:
        print([f"{val:1.6f}" for val in i])

    p = f[0][0]

    for i in range(1, n + 1):
        pd = 1
        for j in range(i):
            pd *= (x - x_list[j])
        p = p + f[0][i] * pd

    return p

print("\n2. Newton's Divided Difference Interpolation")
print("-" * 70)
x_list = [2, 5, 7, 10]
y_list = [4, 25, 49, 100]

print(f"Given data points:")
for i in range(len(x_list)):
    print(f"  ({x_list[i]}, {y_list[i]})")

x = 9
result = newtonDividedDifference(x_list, y_list, x)
print(f"\nResult: P({x}) = {result}")