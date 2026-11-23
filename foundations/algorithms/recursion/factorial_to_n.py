def factorial_to_n(n):
    if n == 0:
        return 1
    return n * factorial_to_n(n-1)

print(factorial_to_n(3))
print(factorial_to_n(5))  # 120
print(factorial_to_n(0))  # 1