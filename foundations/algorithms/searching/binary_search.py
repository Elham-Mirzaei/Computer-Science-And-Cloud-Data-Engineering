def binary_search(customers, search_value):
    left = 0
    right = len(customers) - 1
    while left <= right:
        mid = (left + right) // 2
        if customers[mid] == search_value:
            return mid
        elif customers[mid] < search_value:
            left = mid + 1
        else:
            right = mid - 1
    return "the target was not found" #or return -1

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(binary_search(numbers, 70))