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
