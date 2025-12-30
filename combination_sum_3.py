
k = int(input())
n = int(input())

result = []
path = []

def backtrack(start, total):
    if len(path) == k and total == n:
        result.append(path[:])
        return

    if len(path) > k or total > n:
        return

    for num in range(start, 10):
        path.append(num)
        backtrack(num + 1, total + num)
        path.pop()

backtrack(1, 0)

print(result)
