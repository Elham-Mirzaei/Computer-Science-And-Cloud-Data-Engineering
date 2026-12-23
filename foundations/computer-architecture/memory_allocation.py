import tracemalloc

tracemalloc.start()

numbers = [i for i in range(1_000_000)]

current, peak = tracemalloc.get_traced_memory()

print(f"Current memory: {current / 1024 / 1024:.2f} MB")
print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")


del numbers

current, peak = tracemalloc.get_traced_memory()

print("\nAfter deleting the list:")
print(f"Current memory: {current / 1024 / 1024:.2f} MB")
print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")


numbers = [i for i in range(1_000_000)]
backup = numbers

del numbers

current, peak = tracemalloc.get_traced_memory()
print(f"Memory with backup reference: {current / 1024 / 1024:.2f} MB")