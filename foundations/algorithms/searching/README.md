# Searching Algorithms

## Overview

Searching algorithms are used to find a specific element in a collection of data.

This section covers two fundamental searching algorithms:

- Linear Search
- Binary Search

## 1. Linear Search

Linear Search checks elements one by one until the target is found or the collection is exhausted.

### How it works

1. Start with the first element.
2. Compare the current element with the target.
3. If they match, return the index.
4. Otherwise, continue to the next element.
5. If the target is not found, return `-1`.

### Python implementation

See `linear_search.py`.

### Complexity

| Case | Time Complexity |
|---|---|
| Best | O(1) |
| Average | O(n) |
| Worst | O(n) |

- Space Complexity: O(1)
- Works with sorted and unsorted data.

## 2. Binary Search

Binary Search finds an element by repeatedly dividing the search area in half.

**Important:** Binary Search requires the input data to be sorted.

### How it works

1. Initialize `left` and `right` boundaries.
2. Calculate the middle index.
3. Compare the middle element with the target.
4. If they match, return the middle index.
5. If the middle element is smaller than the target, search the right half.
6. If the middle element is greater than the target, search the left half.
7. Repeat until the target is found or the search area becomes empty.

### Python implementation

See `binary_search.py`.

### Complexity

| Case | Time Complexity |
|---|---|
| Best | O(1) |
| Average | O(log n) |
| Worst | O(log n) |

- Space Complexity: O(1) for the iterative implementation.
- Requires sorted input.

## 3. Linear Search vs. Binary Search

| Feature | Linear Search | Binary Search |
|---|---|---|
| Data must be sorted | No | Yes |
| Best Time | O(1) | O(1) |
| Average Time | O(n) | O(log n) |
| Worst Time | O(n) | O(log n) |
| Space | O(1) | O(1) |

## 4. Practical Considerations

Choosing a searching algorithm depends on the data and the overall workflow.

- For one search in unsorted data, Linear Search is often preferable.
- For sorted data, Binary Search is generally more efficient.
- For many searches on the same dataset, sorting once and then using Binary Search can be worthwhile.
- Sorting has an upfront cost, typically O(n log n), which should be considered.

## Key Takeaways

- Linear Search examines elements sequentially.
- Binary Search eliminates half of the remaining search area with each comparison.
- Binary Search is significantly more efficient for large, sorted datasets.
- Algorithm selection should consider the entire workflow, not just the complexity of an individual operation.

## Topics Covered

- Searching algorithms
- Linear Search
- Binary Search
- Sorted vs. unsorted data
- Time and space complexity
- Algorithm selection and performance trade-offs