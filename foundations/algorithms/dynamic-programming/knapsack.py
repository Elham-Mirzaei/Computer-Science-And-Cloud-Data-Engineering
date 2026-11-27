weights = [2, 3, 4]
values = [3, 4, 5]
capacity = 5

def knapsack(weights, values, capacity):
    dp = [
        [0] * (capacity + 1)
        for _ in range(len(weights) + 1)
    ]
    for i in range(1, len(weights) + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    values[i - 1] + dp[i - 1][w - weights[i - 1]]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[len(weights)][capacity]



print(knapsack(weights, values, capacity))