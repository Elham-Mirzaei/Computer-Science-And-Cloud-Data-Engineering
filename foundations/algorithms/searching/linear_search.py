def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return "target not found"


customers = [104, 109, 112, 118, 125, 131, 140]
print(linear_search(customers, 109))
print(linear_search(customers, 200))
