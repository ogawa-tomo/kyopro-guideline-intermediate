from itertools import combinations

N, M = map(int, input().split())

# point[i][j]: 生徒iが曲jを歌ったときの点数
point: list[list[int]] = []
for _ in range(N):
    A = list(map(int, input().split()))
    point.append(A)

answer = 0
for combi in combinations(range(M), 2):
    t1 = combi[0]
    t2 = combi[1]

    p = 0
    for i in range(N):
        p += max(point[i][t1], point[i][t2])

    answer = max(answer, p)

print(answer)
