def min_energy(heights, k):
    n = len(heights)
    dp = [0] * n

    for i in range(1, n):
        best = float('inf')
        for j in range(max(0, i - k), i):
            cost = dp[j] + abs(heights[i] - heights[j])
            best = min(best, cost)
        dp[i] = best

    return dp[-1]



heights = list(map(int, input().split()))
k = int(input())

print(min_energy(heights, k))
