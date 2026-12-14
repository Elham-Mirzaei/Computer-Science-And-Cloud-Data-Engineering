from multiprocessing import Pool
import os

def calculate_sum(listOfNumbers):
    total = 0
    for i in listOfNumbers:
        total += i
    print("Process ID:", os.getpid())
    return total



def calculate_partial_sum(listOfNumbers, start_end):
    total = 0
    start, end = start_end
    for i in range(start, end):
        total += listOfNumbers[i]
    return total



def create_chunks(listOfNumbers, chunk_size):
    chunks = []
    for i in range(0, len(listOfNumbers), chunk_size):
        chunk = listOfNumbers[i:i + chunk_size]
        chunks.append(chunk)
    return chunks


def calculate_sum_of_chunks(chunks):
    chunk_sum = 0
    for chunk in chunks:
        chunk_sum += calculate_sum(chunk)
    return chunk_sum




if __name__ == "__main__":
    with Pool(processes=4) as pool:
        print(pool)
        numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        chunks = create_chunks(numbers, 4)
        partial_results = pool.map(calculate_sum, chunks)
        print(calculate_sum(numbers))
        print(calculate_partial_sum(numbers, (0, 2)))
        print(create_chunks(numbers, 4))
        print(calculate_sum_of_chunks(chunks))
        print("partial_results: ", partial_results)