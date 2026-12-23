S = input()
N = len(S)

ACGT = {"A", "C", "G", "T"}
answer = 0
for left in range(N):
    if S[left] not in ACGT:
        continue
    right = left
    while right < N - 1 and S[right + 1] in ACGT:
        right += 1

    answer = max(answer, right - left + 1)

print(answer)
