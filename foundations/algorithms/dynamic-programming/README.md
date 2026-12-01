# Dynamic Programming

## Day 19 — Introduction to Dynamic Programming

### 1. What Is Dynamic Programming?

Dynamic Programming (DP) solves smaller subproblems and reuses their results to avoid repeated calculations.

Two important characteristics:
- **Overlapping subproblems:** The same smaller problems occur repeatedly.
- **Optimal substructure:** A larger problem can be solved using solutions to smaller subproblems.

### 2. Fibonacci Sequence

Each Fibonacci number is the sum of the previous two:

- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2)

### 3. Three Approaches

| Approach | Description | Time | Space |
|---|---|---|---|
| Naive recursion | Recalculates subproblems | O(2ⁿ), approximately | O(n) |
| Memoization (Top-down) | Recursion with cached results | O(n) | O(n) |
| Tabulation (Bottom-up) | Iteratively builds results | O(n) | O(1) |

### 4. Memoization vs. Tabulation

**Memoization:**
- Uses recursion.
- Stores calculated results.
- Reuses results when needed.
- Can encounter recursion-depth limitations.

**Tabulation:**
- Uses iteration.
- Starts with base cases.
- Builds larger results from smaller ones.
- Can reduce memory usage.

### 5. Backtracking vs. Dynamic Programming

**Backtracking:** Explores possible choices, undoes unsuccessful choices, and tries alternatives.

**Dynamic Programming:** Solves smaller subproblems, remembers their results, and reuses them to build larger solutions.

### 6. Key Takeaways

- DP avoids repeated calculations.
- Memoization is top-down DP.
- Tabulation is bottom-up DP.
- Both improve Fibonacci from approximately O(2ⁿ) to O(n) time.
- Tabulation can achieve O(1) auxiliary space when only the previous two values are needed.

### Practical Implementation

File: `fibonacci.py`

Implemented and tested:
- Recursive Fibonacci.
- Fibonacci with memoization.
- Fibonacci with bottom-up tabulation.
- Large input: Fibonacci(10,000).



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

## Day 21 — Dynamic Programming: 0/1 Knapsack Problem

### 1. Problem

Given a collection of items, each with a weight and value, choose items to maximize total value without exceeding the backpack's capacity.

In **0/1 Knapsack**, each item can be selected either:
- 0 times (excluded)
- 1 time (included)

Items cannot be divided or selected multiple times.

### 2. Dynamic Programming Approach

Create a 2D DP table:

- Rows represent the number of items considered.
- Columns represent the available backpack capacity.
- Each cell stores the maximum value achievable.

### 3. Base Cases

- `DP(0, w) = 0`: With no items, maximum value is zero.
- `DP(i, 0) = 0`: With zero capacity, no items can be selected.

### 4. Recurrence Relation

If the current item fits:

`DP(i, w) = max(DP(i-1, w), value + DP(i-1, w-weight))`

Otherwise:

`DP(i, w) = DP(i-1, w)`

The two choices are:
- **Exclude:** Keep the best value from the previous row.
- **Include:** Add the current item's value to the best result for the remaining capacity, using only previous items.

Using the previous row ensures that an item cannot be selected more than once.

### 5. Complexity

For `n` items and capacity `W`:

- **Time:** O(n × W)
- **Space:** O(n × W)

This is pseudo-polynomial time because complexity depends on the numeric capacity, not only the number of items.

### 6. Key Takeaways

- Dynamic Programming solves and stores smaller subproblems.
- The DP table considers each item and each possible capacity.
- `max()` compares including and excluding the current item.
- Using the previous row enforces the 0/1 selection rule.
- Unbounded Knapsack differs because it allows items to be reused.

### Practical Implementation

File: `knapsack.py`

Implemented and tested:
- 2D DP table initialization.
- Include-versus-exclude decisions.
- Capacity constraints.
- Maximum-value calculation.
- Sample result: maximum value of 7 for capacity 5.


## Day 22 — Longest Common Subsequence (LCS)

### 1. What is LCS?

The Longest Common Subsequence is the longest sequence of characters that appears in two strings while preserving their relative order.

- **Subsequence:** Characters must remain in order, but don't need to be consecutive.
- **Substring:** Characters must be consecutive.

Example:

```python
text1 = "ABC"
text2 = "ACB"

# LCS length = 2
# Possible LCS: "AB" or "AC"
```

### 2. Dynamic Programming Approach

Define:

`dp[i][j]` = LCS length for the first `i` characters of `text1` and first `j` characters of `text2`.

Recurrence:

- If characters match:

  `dp[i][j] = dp[i-1][j-1] + 1`

- If characters don't match:

  `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`

An extra row and column represent empty prefixes, initialized to zero.

### 3. Reconstructing the LCS

Starting from the bottom-right cell:

- Matching characters: move diagonally and include the character.
- Top value larger: move up.
- Left value larger: move left.
- Equal values: explore both directions to find all possible LCS sequences.

A set stores distinct sequences and automatically removes duplicates.

### 4. Memoization

Using `@lru_cache(maxsize=None)` avoids recalculating the same recursive state `(i, j)`.

The maximum number of distinct states is:

`(m + 1) * (n + 1)`

where `m` and `n` are the lengths of the input strings.

### 5. Complexity

| Operation | Complexity |
|---|---|
| DP table construction | O(m × n) |
| Number of DP states | O(m × n) |
| DP table space | O(m × n) |
| Memoized reconstruction states | O(m × n) |
| All-LCS output storage | Depends on the number and length of distinct LCS sequences |

**Important:** Although memoization limits repeated state calculations, finding and storing all distinct LCS sequences can still require substantial time and memory.

### 6. Implementation

File: `longest_common_subsequence.py`

Implemented:
- DP table construction
- LCS length calculation
- Reconstruction of one or all LCS sequences
- Set-based duplicate elimination
- Recursive reconstruction with memoization

## Day 23 — Longest Increasing Subsequence (LIS)

### 1. Definition

A Longest Increasing Subsequence is the longest sequence of elements that:
- Preserves the original relative order.
- Is strictly increasing.
- Does not require elements to be adjacent.

Example:

`[10, 9, 2, 5, 3, 7, 101, 18]`

One LIS is `[2, 5, 7, 101]`, with length 4.

### 2. Dynamic Programming — O(n²)

Define:

`dp[i]` = length of the longest increasing subsequence ending exactly at index `i`.

Initialize every value to 1 because each individual element forms a subsequence of length 1.

Transition:

If `numbers[i] > numbers[j]`:

`dp[i] = max(dp[i], dp[j] + 1)`

The final LIS length is:

`max(dp)`

Complexity:
- Time: O(n²)
- Space: O(n)

### 3. Reconstructing the subsequence

Use a `previous` array to store predecessor indexes.

- `previous[i] = j` means the subsequence ending at index `i` extends the subsequence ending at index `j`.
- `-1` indicates that no predecessor exists.

Find the index of the maximum DP value, follow predecessor indexes backward, and reverse the collected elements.

### 4. Optimized LIS — O(n log n)

Maintain a list called `tails`.

`tails[k]` represents the smallest possible ending value of an increasing subsequence of length `k + 1` found so far.

For every input number:
- Append it if it is greater than the last element of `tails`.
- Otherwise, replace the first element greater than or equal to it.

Use Python's `bisect_left()` to find the replacement position efficiently.

The LIS length is:

`len(tails)`

Complexity:
- Time: O(n log n)
- Space: O(n)

**Important:** `tails` does not necessarily represent an actual subsequence in the original input order. It is used to calculate the LIS length.

### 5. Key Takeaways

- Dynamic programming solves LIS in O(n²).
- Binary search optimizes LIS length calculation to O(n log n).
- Predecessor tracking allows reconstruction of an actual LIS.
- Strictly increasing sequences do not allow equal consecutive values.
- Optimized LIS reconstruction requires additional predecessor tracking and is reserved for an advanced topic.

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