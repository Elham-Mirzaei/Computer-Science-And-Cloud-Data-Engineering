from bisect import bisect_left

def longest_increasing_subsequence(numbers):
    dp = []
    if numbers is None or len(numbers) == 0:
        return 0
    previous = [-1] * len(numbers)
    for num in numbers:
        dp.append(1)
    for i in range(1, len(dp)):
        for j in range(i):
            if numbers[i] > numbers[j] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                previous[i] = j
    end = max(range(len(dp)), key=lambda i: dp[i])
    current = end
    sequence = []

    while current != -1:
        sequence.append(numbers[current])
        current = previous[current]
    sequence.reverse()

    print(end)
    print(numbers[end])
    print("sequence: ", sequence)
    print(dp)
    print(previous)
    return max(dp)

def lis_length_optimized(numbers):
    tails = []
    if numbers is None or len(numbers) == 0:
        return 0
    for num in numbers:
        if not tails or num > tails[-1]:
            tails.append(num)
        else:
            position = bisect_left(tails, num)
            tails[position] = num
        print(tails)
    return len(tails)


numbers = [3, 10, 2, 1, 20]

print(longest_increasing_subsequence(numbers))

print(lis_length_optimized(numbers))