def min_cost_climbing_stairs(cost):
    if cost == []:
        return 0
    if len(cost) == 1:
        return cost[0]
    dp = [0] * len(cost)
    dp[0] = cost[0]
    dp[1] = cost[1]
    for i in range(2, len(cost)):
        dp[i] = min(dp[i-1], dp[i-2]) + cost[i]
    return min(dp[-1], dp[-2])

def min_cost_climbing_stairs_optimized(cost):

    if cost == []:
        return 0
    if len(cost) == 1:
        return cost[0]

    prev2 = cost[0]
    prev1 = cost[1]

    for i in range(2, len(cost)):
        current = min(prev1, prev2) + cost[i]
        prev2 = prev1
        prev1 = current

    return min(prev1, prev2)


cost = [10, 15, 20]
print(min_cost_climbing_stairs(cost))
print(min_cost_climbing_stairs_optimized(cost))