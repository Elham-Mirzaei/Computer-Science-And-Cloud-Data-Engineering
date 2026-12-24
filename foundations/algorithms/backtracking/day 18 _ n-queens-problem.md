## Day 18 — N-Queens Problem

### 1. Problem Description

The N-Queens problem asks us to place N queens on an N × N chessboard so that no two queens attack each other.

A queen can attack another queen if they share:
- The same row
- The same column
- The same diagonal

For a 4 × 4 board, we must place four queens.

### 2. Strategy: One Queen per Row

We place exactly one queen in each row, moving from top to bottom.

This automatically prevents row conflicts.

We only need to check:
- Whether the column is occupied.
- Whether the upper-left diagonal contains a queen.
- Whether the upper-right diagonal contains a queen.

### 3. Checking Diagonal Conflicts

Two positions `(row1, column1)` and `(row2, column2)` share a diagonal when:

```python
abs(row1 - row2) == abs(column1 - column2)
```

When placing queens row by row, we only need to inspect previous rows.

**Upper-left diagonal:**
- Decrease row by 1.
- Decrease column by 1.

**Upper-right diagonal:**
- Decrease row by 1.
- Increase column by 1.

### 4. The `is_safe()` Function

The function checks whether a queen can safely be placed at a given position.

It returns:
- `False` if another queen conflicts with the position.
- `True` if the position is safe.

### 5. Backtracking Algorithm

The recursive solver follows these steps:

1. Start at row 0.
2. Try every column in the current row.
3. Check whether the position is safe.
4. Place a queen if the position is safe.
5. Recursively process the next row.
6. Remove the queen after the recursive call returns.
7. Try the next column.

The base case is:

```python
if row == len(board):
```

This means all rows have been processed successfully and all N queens have been placed.

### 6. Saving Solutions

When a valid solution is found, we save a copy of the board:

```python
solution = [line.copy() for line in board]
solutions.append(solution)
```

A separate copy is necessary because backtracking continues to modify the original board.

A shallow copy such as `board.copy()` only copies the outer list. The inner row lists remain shared.

### 7. Results for a 4 × 4 Board

The 4-Queens problem has exactly two solutions:

**Solution 1:**

```text
. Q . .
. . . Q
Q . . .
. . Q .
```

**Solution 2:**

```text
. . Q .
Q . . .
. . . Q
. Q . .
```

### 8. Complexity

For an N × N board:

- **Time complexity:** O(N!) as a commonly used upper bound for row-by-row search with column constraints; diagonal checks add pruning.
- **Board space:** O(N²).
- **Recursion depth:** O(N).
- **Additional space:** Depends on how many solutions are stored.

### 9. Key Takeaways

- Backtracking explores possible choices and undoes unsuccessful choices.
- Constraint checking eliminates invalid possibilities early.
- Recursion processes one row at a time.
- The base case identifies a complete solution.
- Copying nested lists preserves solutions while the working board changes.
- The N-Queens problem is a classic example of constraint-based backtracking.
