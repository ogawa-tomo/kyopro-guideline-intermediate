# AC
from itertools import product


N = int(input())
S = list(map(int, list(input())))


answer = 0
for pattern in product(range(10), repeat=3):
    for i in range(N):
        if S[i] == pattern[0]:
            for j in range(i + 1, N):
                if S[j] == pattern[1]:
                    for k in range(j + 1, N):
                        if S[k] == pattern[2]:
                            answer += 1
                            break
                    break
            break
print(answer)
