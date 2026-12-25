# TLE
from itertools import combinations

N = int(input())
S = list(map(int, list(input())))

answer_set: set[str] = set()
for combi in combinations(range(N), 3):
    nums: list[int] = []
    for c in combi:
        nums.append(S[c])
    answer_set.add(("".join([str(n) for n in nums])))

# print(answer_set)
print(len(answer_set))
