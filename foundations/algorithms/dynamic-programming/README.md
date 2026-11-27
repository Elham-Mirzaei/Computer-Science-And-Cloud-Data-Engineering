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