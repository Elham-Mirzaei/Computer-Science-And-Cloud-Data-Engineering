def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    small = []
    great = []
    for number in arr[:-1]:
        if number >= pivot:
            great.append(number)
        else:
            small.append(number)
    return quick_sort(small) + [pivot] + quick_sort(great)

numbers = [7, 3, 5, 2, 5]
print(quick_sort(numbers))