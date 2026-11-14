# Day 7 — Review and Consolidation

## 1. Time and Space Complexity

### Time Complexity
Measures how the amount of work an algorithm performs grows with input size.

- O(1): Constant time — accessing an element by index.
- O(n): Linear time — iterating through a list.
- O(log n): Logarithmic time — binary search on sorted data.
- O(n²): Quadratic time — nested loops over the same input.

### Space Complexity
Measures how additional memory usage grows with input size.

- O(1): Constant additional space — maintaining a running total.
- O(n): Linear additional space — creating a new list containing n elements.

**Important distinction:**
- Updating an existing variable does not create additional storage for every iteration.
- Appending elements to a new list makes that list grow with the input.

## 2. Lists, Dictionaries and Sets

| Data structure | Main purpose | Average lookup |
|---|---|---|
| List | Ordered collection; duplicates allowed | O(n) |
| Dictionary | Key-value storage | O(1) |
| Set | Unique elements and membership checks | O(1) |

## 3. Stacks and Queues

### Stack
- LIFO: Last In, First Out.
- Operations: push, pop, peek.
- Applications: undo functionality and DFS.

### Queue
- FIFO: First In, First Out.
- Operations: enqueue, dequeue, peek.
- Applications: task processing and BFS.

Python's `collections.deque` is suitable for efficient queue operations.

## 4. Trees and Traversal

A tree is a hierarchical data structure consisting of nodes and edges.

### BFS
- Breadth-First Search.
- Visits nodes level by level.
- Uses a queue.

### DFS
- Depth-First Search.
- Explores deeply before backtracking.
- Uses a stack or recursion.

### Depth-First Traversal Orders

| Traversal | Order |
|---|---|
| Preorder | Root → Left → Right |
| Inorder | Left → Root → Right |
| Postorder | Left → Right → Root |

## 5. Practical Exercise: Customer Transaction Aggregation

Implemented a Python function that calculates the total transaction amount per customer using a dictionary.

```python
def get_transactions_amount(transactions):
    transactions_amount = {}

    for transaction in transactions:
        customer_id = transaction["customer_id"]
        amount = transaction["amount"]

        if customer_id in transactions_amount:
            transactions_amount[customer_id] += amount
        else:
            transactions_amount[customer_id] = amount

    return transactions_amount
```

### Complexity Analysis

For n transactions and k unique customers:

- Time complexity: O(n) average.
- Additional space complexity: O(k).

The dictionary stores one entry per unique customer.

## 6. Key Takeaways

- Choose data structures based on the operations required.
- Dictionaries and sets provide average O(1) lookup and membership checks.
- Updating an existing variable requires constant additional space.
- Creating a new collection that grows with input requires additional memory.
- Stacks and queues are fundamental to traversal and task processing.
- Trees represent hierarchical relationships.
- Always consider both time and space complexity when designing algorithms.