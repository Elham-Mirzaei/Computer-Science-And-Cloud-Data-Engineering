def sum_to_n(n):
    if n == 0:
        return 0

    return n + sum_to_n(n - 1)

print(sum_to_n(5))
print(sum_to_n(3))  # Expected: 6
print(sum_to_n(0))  # Expected: 0