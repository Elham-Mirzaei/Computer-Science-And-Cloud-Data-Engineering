# Sorting Algorithms

## Overview

Sorting is the process of arranging data in a specific order, such as ascending or descending.

Sorting is important in data engineering because it helps with:
- Organizing records and transactions.
- Processing time-series data.
- Preparing data for efficient searching.
- Merging datasets.
- Supporting analytical operations.

**Important:** Binary Search requires sorted data.

## 1. Bubble Sort

Bubble Sort repeatedly compares adjacent elements and swaps them if they are in the wrong order.

The largest element gradually moves to the end of the list during each pass.

**Complexity:**

| Case | Time |
|---|---|
| Best (optimized) | O(n) |
| Average | O(n²) |
| Worst | O(n²) |

- Space complexity: O(1)
- Stable: Yes
- In-place: Yes

Implementation: `bubble_sort.py`

## 2. Selection Sort

Selection Sort repeatedly finds the smallest element in the unsorted portion and moves it to the correct position.

Unlike Bubble Sort, it performs at most one swap per pass.

**Complexity:**

| Case | Time |
|---|---|
| Best | O(n²) |
| Average | O(n²) |
| Worst | O(n²) |

- Space complexity: O(1)
- Stable: No (standard implementation)
- In-place: Yes

Implementation: `selection_sort.py`

## 3. Insertion Sort

Insertion Sort builds a sorted portion of the list from left to right.

It takes the next element, shifts larger elements to the right, and inserts the element into its correct position.

It performs particularly well on small or nearly sorted datasets.

**Complexity:**

| Case | Time |
|---|---|
| Best | O(n) |
| Average | O(n²) |
| Worst | O(n²) |

- Space complexity: O(1)
- Stable: Yes
- In-place: Yes

Implementation: `insertion_sort.py`

## 4. Merge Sort

Merge Sort uses the Divide and Conquer approach.

1. Divide the list into two halves.
2. Recursively divide each half until individual elements remain.
3. Merge the smaller sorted lists into larger sorted lists.
4. Continue until the entire list is sorted.

**Complexity:**

| Case | Time |
|---|---|
| Best | O(n log n) |
| Average | O(n log n) |
| Worst | O(n log n) |

- Space complexity: O(n) for the array-based implementation.
- Stable: Yes, with the comparison used in this implementation.
- In-place: No

Implementation: `merge_sort.py`

## 5. Quick Sort

Quick Sort also uses Divide and Conquer.

1. Select a pivot element.
2. Partition the remaining elements into smaller and greater-or-equal groups.
3. Recursively sort both groups.
4. Combine the sorted groups around the pivot.

This implementation chooses the last element as the pivot and returns a new sorted list.

**Complexity:**

| Case | Time |
|---|---|
| Best | O(n log n) |
| Average | O(n log n) |
| Worst | O(n²) |

- Extra space: O(n) for this list-based implementation.
- Stable: No
- In-place: No

Implementation: `quick_sort.py`

**Important:** Choosing the last element as pivot can produce unbalanced partitions, particularly with already sorted or reverse-sorted input.

## 6. Algorithm Comparison

| Algorithm | Best | Average | Worst | Extra Space |
|---|---|---|---|---|
| Bubble Sort (optimized) | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort (implementation here) | O(n log n) | O(n log n) | O(n²) | O(n) |

## 7. Important Concepts

### Big O and logarithms

- O(log n): The problem size is repeatedly divided, as in Binary Search.
- O(n log n): n elements are processed across approximately log n levels, as in Merge Sort.
- O(n²): The number of operations grows quadratically, as in Bubble Sort.

For large datasets, O(n log n) generally scales much better than O(n²).

### Sorting trade-offs

- Bubble Sort: Simple, but inefficient for large datasets.
- Selection Sort: Performs fewer swaps, but still requires O(n²) comparisons.
- Insertion Sort: Useful for small or nearly sorted datasets.
- Merge Sort: Predictable performance, but requires additional memory.
- Quick Sort: Efficient on average, but pivot selection affects performance.

## 8. Practical Applications in Data Engineering

Sorting is useful for:
- Ordering events by timestamp.
- Preparing records for merge operations.
- Organizing transaction data.
- Supporting efficient search operations.
- Processing ordered datasets.
- Implementing parts of distributed data-processing systems.

In production Python applications, built-in `sorted()` and `.sort()` are generally preferred over manually implemented sorting algorithms.

Understanding these algorithms helps explain their performance and trade-offs.

## Learning Outcomes

After this session, I can:

- Explain how Bubble Sort, Selection Sort and Insertion Sort work.
- Understand the Divide and Conquer approach.
- Implement Merge Sort and Quick Sort.
- Explain the difference between O(n²) and O(n log n).
- Identify best, average and worst-case complexity.
- Understand how pivot selection affects Quick Sort performance.
- Compare sorting algorithms based on time and space complexity.