A, B, C, X, Y = map(int, input().split())

answer = A * X + B * Y
while X > 0 or Y > 0:
    tmp = answer
    if X > 0:
        X -= 1
        tmp -= A
    if Y > 0:
        Y -= 1
        tmp -= B
    tmp += 2 * C
    answer = min(answer, tmp)

print(answer)
