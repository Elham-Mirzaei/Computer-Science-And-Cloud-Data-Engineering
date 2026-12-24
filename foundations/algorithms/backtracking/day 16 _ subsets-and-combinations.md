## Day 16 — Subsets and Combinations

### 1. Subsets

A subset is a selection of elements from a collection. Order does not matter.

For `[1, 2, 3]`, all subsets are:

```text
[]
[1]
[2]
[3]
[1, 2]
[1, 3]
[2, 3]
[1, 2, 3]
```

Each element has two choices:
- Include it.
- Exclude it.

For `n` elements, the total number of subsets is:

\[
2^n
\]

### 2. Combinations

A combination is a subset with a specific number of elements. Order does not matter.

For example, the combinations of 2 elements from `[1, 2, 3, 4]` are:

```text
[1, 2]
[1, 3]
[1, 4]
[2, 3]
[2, 4]
[3, 4]
```

The number of combinations is:

\[
\binom{n}{k}=\frac{n!}{k!(n-k)!}
\]

Where:
- `n` = total number of elements.
- `k` = number of selected elements.

### 3. Backtracking for Subset Generation

The algorithm explores two choices for each element:

1. Include the current element.
2. Undo that choice and exclude the current element.

```python
path.append(number)
generate_subsets(numbers, index + 1, path)
path.pop()
generate_subsets(numbers, index + 1, path)
```

- `append()` makes a choice.
- The recursive call explores that choice.
- `pop()` undoes the choice.
- The second recursive call explores the alternative.

### 4. Pruning

Pruning stops exploring a branch when it cannot produce a valid result.

For combinations of exactly `k` elements:
- Stop if the selected path already contains `k` elements and print it.
- Stop if there are no elements left to consider.
- Avoid branches that cannot reach the required size.

Pruning reduces unnecessary exploration.

### 5. Complexity

| Measure | Complexity |
|---|---|
| Generate all subsets | O(2ⁿ) outputs |
| Recursion stack | O(n) |
| Number of combinations of size k | C(n, k) |

The total number of elements across all generated subsets is O(n × 2ⁿ).

### Key Takeaways

- Subsets ignore ordering.
- Permutations consider ordering.
- Every element has an include/exclude decision.
- `append()` and `pop()` support backtracking.
- Pruning avoids exploring branches that cannot produce valid results.
- Combinations select a fixed number of elements from a collection.
