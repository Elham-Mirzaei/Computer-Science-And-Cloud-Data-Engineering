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
