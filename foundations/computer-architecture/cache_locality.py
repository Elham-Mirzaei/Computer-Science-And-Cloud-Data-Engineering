import numpy as np
import time

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

for row in matrix:
    for number in row:
        print(number)



for col in range(matrix.shape[1]):
    for row in range(matrix.shape[0]):
        print(matrix[row, col])


def row_wise(matrix):
    total = 0
    for row in range(matrix.shape[0]):
        for col in range(matrix.shape[1]):
            total += matrix[row, col]
    return total


def column_wise(matrix):
    total = 0
    for col in range(matrix.shape[1]):
        for row in range(matrix.shape[0]):
            total += matrix[row, col]
    return total


def measure_performance(function, matrix, repetitions=5):
    times = []

    for _ in range(repetitions):
        start = time.perf_counter()
        function(matrix)
        elapsed = time.perf_counter() - start
        times.append(elapsed)

    return sum(times) / len(times)




matrix = np.random.rand(5000, 5000)
start = time.perf_counter()
row_time = measure_performance(row_wise, matrix)
row_wise(matrix)

column_time = measure_performance(column_wise, matrix)
column_wise(matrix)

print("Average row-wise:", row_time)
print("Average column-wise:", column_time)