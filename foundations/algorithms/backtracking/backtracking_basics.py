def generate_sequences(numbers, path):
    if not numbers:
        return
    if len(path) == 2:
        print("Current path:", path)
        return
    for number in numbers:
        newPath = path.copy()
        newPath.append(number)
        remaining = [n for n in numbers if n != number]
        generate_sequences(remaining, newPath)


numbers = [1, 2, 3]
generate_sequences(numbers, [])
