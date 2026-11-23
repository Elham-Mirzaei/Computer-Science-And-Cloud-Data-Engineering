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