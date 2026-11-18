import heapq

numbers = [7, 3, 9, 2, 5]

heapq.heapify(numbers)
print("numbers= ", numbers)

added = heapq.heappush(numbers, 4)

sorted_numbers=[]

while numbers:
    sorted_numbers.append(heapq.heappop(numbers))

print("sorted= ", sorted_numbers)


#################################################################
# priority Queue #
priority_queue = [
    (0, "A"),
    (5, "B"),
    (2, "C"),
    (7, "D")
]

heapq.heapify(priority_queue)
print("priority_queue= ", priority_queue)
sorted_priority_queue = []
while priority_queue:
    sorted_priority_queue.append(heapq.heappop(priority_queue))
print("sorted_priority_queue= ", sorted_priority_queue)
