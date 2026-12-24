## Day 17 — Practical Backtracking: Maze Solver

### 1. Problem

Implement a maze solver that finds a path from a start position (`S`) to an exit (`E`).

Maze representation:

- `S` = Start
- `E` = Exit
- `.` = Open cell
- `#` = Wall

Each position is represented by a tuple `(row, column)`.

### 2. Validating Positions

The `is_valid()` function checks whether a position:

- Is inside the maze boundaries.
- Is not a wall.

```python
def is_valid(maze, row, column):
    if row < 0 or row >= len(maze):
        return False

    if column < 0 or column >= len(maze[0]):
        return False

    if maze[row][column] == "#":
        return False

    return True
```

### 3. DFS and Backtracking

The `solve_maze()` function uses recursive Depth-First Search (DFS).

Steps:

1. Reject invalid positions.
2. Reject positions already visited.
3. Add the current position to `visited` and `path`.
4. Check whether the exit has been reached.
5. Explore neighboring positions recursively.
6. If all directions fail, remove the current position from `path` and return `False`.

Possible directions:

| Direction | Row change | Column change |
|---|---:|---:|
| Up | -1 | 0 |
| Down | 1 | 0 |
| Left | 0 | -1 |
| Right | 0 | 1 |

### 4. Path and Visited

Two data structures have different responsibilities:

- `path`: Stores the current route being explored. When backtracking, remove the last position using `path.pop()`.
- `visited`: Stores all positions already explored. Positions remain marked to prevent revisiting them.

We use:
- A list for `path`.
- A set for `visited`.

### 5. Complexity

For a maze with `R` rows and `C` columns:

| Resource | Complexity |
|---|---|
| Time | O(R × C) |
| Space | O(R × C) |

Each cell is processed at most once, and each cell has at most four neighbors.

Space complexity includes the visited set, path, and recursive call stack.

### 6. Key Takeaways

- DFS explores one direction deeply before trying alternatives.
- Recursion allows the algorithm to explore neighboring cells.
- Backtracking reverses a choice when it leads to a dead end.
- A visited set prevents infinite loops.
- A path list records the route currently being explored.
- Recursive calls return `True` when the exit is found, propagating success back to the starting call.

### 7. Practical Implementation

File: `maze_solver.py`

Implemented:
- `is_valid()` for boundary and wall validation.
- `solve_maze()` for recursive DFS and backtracking.
- Coordinate-based navigation.
- Path reconstruction using a list.
- Cycle prevention using a set.
