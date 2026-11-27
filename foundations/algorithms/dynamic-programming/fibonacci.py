memo = {
        0: 0,
        1: 1,
    }

def fibonacci(n, memo):
    if n in memo:
        return memo[n]
    else:
        memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
        return memo[n]

def fibonacci_bottom_up(n):
    a = 0
    b = 1
    for i in range(n):
        a, b = b, a + b
    return a


# print(memo)
# print(fibonacci(999, memo))
# print(memo)

print(fibonacci_bottom_up(1))