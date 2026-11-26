# Backtracking

## Day 15 — Backtracking Fundamentals

### 1. What Is Backtracking?

Backtracking is a problem-solving technique that explores different possible choices to find valid solutions.

When a choice leads to a dead end or an invalid solution, the algorithm goes back to a previous decision point and tries another option.

The general process:

1. Make a choice.
2. Explore the consequences.
3. If the choice fails or the current solution is complete, return.
4. Try another available choice.

### 2. Recursion vs. Backtracking

- **Recursion:** A programming technique where a function calls itself.
- **Backtracking:** A problem-solving strategy that explores choices and reverses them when necessary.

Backtracking is often implemented using recursion.

### 3. Example: Generating Sequences

Given:

```python
numbers = [1, 2, 3]
```

Generate all possible sequences of length 2 without repeating numbers.

Expected results:

```text
[1, 2]
[1, 3]
[2, 1]
[2, 3]
[3, 1]
[3, 2]
```

### 4. Important Concepts

**Current path**

The choices selected so far.

**Available choices**

The elements that can still be selected.

**Copying a path**

```python
new_path = path.copy()
```

Creates an independent list so that changes to one path do not modify another.

**Removing a selected choice**

```python
remaining = [n for n in number if n != number]
```

Creates a list containing the choices that have not yet been selected.

**Base case**

Stops recursion when no choices remain or the required solution is complete.

### 5. Python Implementation

File: `backtracking_basics.py`

The implementation uses:

- A recursive function.
- A list to represent the current path.
- List copying to preserve independent paths.
- A list comprehension to remove selected elements.
- Base cases to stop recursion.

### 6. Where Is Backtracking Used?

Backtracking is useful for:

- Generating permutations and combinations.
- Solving mazes.
- Sudoku solvers.
- N-Queens problem.
- Exploring possible paths in graphs.
- Constraint-satisfaction problems.

### 7. Key Takeaways

- Backtracking explores possible choices systematically.
- Recursion allows the algorithm to explore multiple levels of decisions.
- A copied path prevents one branch from modifying another.
- Base cases prevent unnecessary recursive calls.
- When a recursive call finishes, execution resumes at the previous decision point, allowing another choice to be explored.

### 8. Project File

```text
foundations/
└── algorithms/
    └── backtracking/
        ├── README.md
        └── backtracking_basics.py
```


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