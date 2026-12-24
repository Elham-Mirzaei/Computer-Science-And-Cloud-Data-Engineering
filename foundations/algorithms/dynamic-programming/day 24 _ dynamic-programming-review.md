## Day 24 — Dynamic Programming Review

### Minimum Cost Climbing Stairs

**Problem:** Find the minimum cost to reach the top of a staircase. You can start at stair 0 or 1 and move one or two steps at a time.

**DP state:**

`dp[i]` = minimum cost to reach stair `i`, including the cost of landing on it.

**Base cases:**
- `dp[0] = cost[0]`
- `dp[1] = cost[1]`

**Recurrence:**

`dp[i] = min(dp[i-1], dp[i-2]) + cost[i]`

**Final result:**

`min(dp[-1], dp[-2])`

The top is beyond the last stair, so the final move can come from either of the last two stairs.

### Space Optimization

The recurrence only requires the previous two DP values.

Instead of storing the entire DP array, maintain:
- `prev2`: value from two positions back
- `prev1`: value from the previous position
- `current`: newly calculated value

Update the variables after each calculation.

| Approach | Time | Space |
|---|---:|---:|
| Tabulation with DP array | O(n) | O(n) |
| Space-optimized tabulation | O(n) | O(1) |

**Key takeaway:** DP memory can often be reduced when each state depends only on a fixed number of previous states.
