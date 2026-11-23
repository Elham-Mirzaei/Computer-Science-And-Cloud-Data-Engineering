# Recursion

## 1. What is Recursion?

Recursion is a programming technique in which a function calls itself to solve a smaller version of a problem.

Every recursive function needs two important parts:

- **Base case:** The condition that stops recursion.
- **Recursive case:** The part where the function calls itself with a smaller or simpler input.

Without a base case, recursion may continue until Python raises a `RecursionError`.

## 2. The Call Stack

Python uses a call stack to keep track of active function calls.

- Each function call gets its own local variables.
- Each call remembers where it paused.
- When a deeper call returns, the previous call resumes.
- Calls are completed in LIFO order (Last In, First Out).

This process is called **stack unwinding**.

## 3. Sum of Numbers

Calculate the sum from 1 to n.

Example:

`sum_to_n(4) = 4 + 3 + 2 + 1 = 10`

Recursive definition:

- Base case: `sum_to_n(0) = 0`
- Recursive case: `n + sum_to_n(n - 1)`

Implementation: `recursion_basics.py`

Time complexity: O(n)

Auxiliary space complexity: O(n), due to the call stack.

## 4. Factorial

Factorial multiplies a positive integer by every positive integer below it down to 1.

Examples:

- `3! = 3 × 2 × 1 = 6`
- `4! = 4 × 3 × 2 × 1 = 24`
- `5! = 5 × 4 × 3 × 2 × 1 = 120`

Important special case:

`0! = 1`

Recursive definition:

- Base case: `factorial(0) = 1`
- Recursive case: `n × factorial(n - 1)`

Implementation: `factorial_to_n.py`

Time complexity: O(n)

Auxiliary space complexity: O(n), due to the call stack.

## 5. Recursion vs. Iteration

| Aspect | Recursion | Iteration |
|---|---|---|
| Mechanism | Function calls itself | Loops |
| Stopping condition | Base case | Loop condition |
| Memory | Uses call stack | Usually less memory |
| Performance | Function-call overhead | Usually faster |
| Limitation | Python recursion depth | Potential infinite loop |

For simple calculations such as summing numbers, iteration is generally more memory-efficient in Python.

## 6. Where Recursion Is Useful

Recursion is especially useful for problems with hierarchical or self-similar structures.

Examples:

- Tree traversal
- Merge Sort
- Quick Sort
- Directory and file-system traversal
- Nested data structures

## Key Takeaways

1. Every recursive function needs a base case.
2. Each recursive call has its own local variables.
3. Recursive calls pause until deeper calls return.
4. The call stack follows LIFO order.
5. Recursion is not always faster or more memory-efficient than iteration.
6. Recursion is particularly useful for hierarchical and divide-and-conquer problems.