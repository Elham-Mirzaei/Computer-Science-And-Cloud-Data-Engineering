def generate_subsets(numbers, index, path):
    if len(path) > 2:
        return
    if len(path) == 2:
        print(path)
        return
    if index == len(numbers):
        return

    number = numbers[index]

    path.append(number)
    generate_subsets(numbers, index + 1, path)
    path.pop()
    generate_subsets(numbers, index + 1, path)

numbers = [1, 2, 3, 4, 5]
path = []

generate_subsets(numbers, 0, [])