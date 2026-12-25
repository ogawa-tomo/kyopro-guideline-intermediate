# AC
from collections import defaultdict
from typing import Callable


# 二分探索
def most_right_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = min_i - 1
    ng = max_i + 1
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok < min_i:
        return None
    return ok


# 二分探索
def most_left_ok(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    ok = max_i + 1
    ng = min_i - 1
    while ok - ng > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    if ok > max_i:
        return None
    return ok


def left_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_right_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return i - min_i + 1


def right_ok_count(min_i: int, max_i: int, is_ok: Callable[[int], bool]):
    i = most_left_ok(min_i, max_i, is_ok)
    if i is None:
        return 0
    return max_i - i + 1


N = int(input())
S = list(map(int, list(input())))

# indice[n]: nが登場するインデックスのリスト
indice: defaultdict[int, list[int]] = defaultdict(list)
for i in range(N):
    s = S[i]
    indice[s].append(i)

for i in range(10):
    indice[i].sort()

answer = 0
for n1 in range(10):
    for n2 in range(10):
        for n3 in range(10):
            pattern = [n1, n2, n3]
            i = -1
            ok = True
            for n in pattern:
                i_index = most_left_ok(
                    0, len(indice[n]) - 1, lambda j: indice[n][j] > i
                )
                if i_index is None:
                    ok = False
                    break
                i = indice[n][i_index]
            if ok:
                answer += 1

print(answer)
