def factorial_iterative(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

print(factorial_iterative(5))  # Output: 120