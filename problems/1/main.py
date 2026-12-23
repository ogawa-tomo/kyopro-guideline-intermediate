while True:
    n, x = map(int, input().split())
    if n == 0 and x == 0:
        break

    answer = 0
    for i in range(1, n - 1):
        for j in range(i + 1, n):
            for k in range(j + 1, n + 1):
                # print(i, j, k)
                if i + j + k == x:
                    answer += 1

    print(answer)
