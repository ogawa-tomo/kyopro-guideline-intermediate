from itertools import combinations

while True:
    n, x = map(int, input().split())
    if n == 0 and x == 0:
        break

    answer = 0
    for combi in combinations([i + 1 for i in range(n)], 3):
        # print(combi)
        if sum(combi) == x:
            answer += 1

    print(answer)
