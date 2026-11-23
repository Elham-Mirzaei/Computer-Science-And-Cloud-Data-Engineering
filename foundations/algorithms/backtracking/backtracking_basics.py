numbers = [1, 2, 3]

for number in numbers:
    path = []
    path.append(number)
    for secondNumber in numbers:
        newPath = []
        if number != secondNumber:
            path.append(secondNumber)
            print(path)
    print(path)