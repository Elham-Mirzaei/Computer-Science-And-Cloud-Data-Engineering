## Day 20 — Dynamic Programming: Climbing Stairs

### 1. Problem

Given a staircase with `n` steps, you can climb either 1 or 2 steps at a time.

The goal is to calculate how many distinct ways there are to reach the top.

### 2. Recurrence Relation

To reach step `n`, the final move must come from either:
- Step `n-1` (one step)
- Step `n-2` (two steps)

Therefore:

`ways(n) = ways(n-1) + ways(n-2)`

Base cases:

- `ways(0) = 1`
- `ways(1) = 1`

This is a shifted Fibonacci sequence:

`ways(n) = F(n+1)`

### 3. Three Approaches

| Approach | Time | Space |
|---|---|---|
| Naive recursion | O(2ⁿ), approximately | O(n) |
| Memoization (Top-down) | O(n) | O(n) |
| Tabulation (Bottom-up) | O(n) | O(1) |

### 4. Memoization vs. Tabulation

**Memoization:**
- Uses recursion.
- Stores calculated results in a dictionary.
- Reuses previously calculated results.
- Avoids repeated calculations.
- Can encounter recursion-depth limitations.

**Tabulation:**
- Uses iteration.
- Builds results from smaller subproblems.
- Only retains the previous two values for this problem.
- Avoids recursive call-stack limitations.
- Uses constant auxiliary space.

### 5. Key Takeaways

- The same problem can be solved using different DP approaches.
- Memoization is top-down dynamic programming.
- Tabulation is bottom-up dynamic programming.
- Both reduce the time complexity to O(n).
- Bottom-up can achieve O(1) auxiliary space when only the previous two results are needed.

### Practical Implementation

File: `climbing_stairs.py`

Implemented and tested:
- Recursive solution.
- Memoized solution.
- Bottom-up iterative solution.
- Test cases from 0 to 40 steps.
