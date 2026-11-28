from functools import lru_cache

text1 = "ABCBDAB"
text2 = "BDCABA"

def longest_common_subsequence(text1, text2):
    dp = [
        [0] * (len(text2) + 1)
        for _ in range(len(text1) + 1)
    ]

    @lru_cache(maxsize=None)
    def find_all_lcs(i, j):
        if i == 0 or j == 0:
            return {""}
        if text1[i - 1] == text2[j - 1]:
            results = set()
            for subsequence in find_all_lcs(i - 1, j - 1):
                results.add(subsequence + text1[i - 1])
            return results
        if dp[i - 1][j] > dp[i][j - 1]:
            return find_all_lcs(i - 1, j)
        if dp[i][j - 1] > dp[i - 1][j]:
            return find_all_lcs(i, j - 1)
        if dp[i - 1][j] == dp[i][j - 1]:
            up_results = find_all_lcs(i - 1, j)
            left_results = find_all_lcs(i, j - 1)
            return up_results | left_results

    i = len(text1)
    j = len(text2)
    lcs = []
    for row in range(1, len(text1) + 1):
        for column in range(1, len(text2) + 1):
            if text1[row - 1] == text2[column - 1]:
                dp[row][column] = dp[row - 1][column - 1] + 1
            else:
                dp[row][column] = max(dp[row - 1][column], dp[row][column - 1])
    all_sequences = find_all_lcs(len(text1), len(text2))
    return dp[len(text1)][len(text2)], all_sequences


print(longest_common_subsequence(text1, text2))