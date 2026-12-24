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
