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
