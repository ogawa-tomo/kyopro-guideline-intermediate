N = int(input())

answer = 0
for i in range(1, N + 1):
    count = 0
    for j in range(i + 1):
        if j % 2 == 0:
            continue
        if i % j == 0:
            count += 1

    if count == 8:
        answer += 1

print(answer)
