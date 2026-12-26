# PyPyだとMLE、CPythonだとTLE
# 昔の問題なのでメモリ制限が小さい
from itertools import permutations


class Point:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __eq__(self, other) -> bool:
        if not isinstance(other, Point):
            raise
        return self.x == other.x and self.y == other.y

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __repr__(self) -> str:
        return str((self.x, self.y))


def area(p1: Point, p2: Point):
    return (p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2


N = int(input())

points: set[Point] = set()
for _ in range(N):
    x, y = map(int, input().split())
    point = Point(x, y)
    points.add(point)


answer = 0
for p1, p2 in permutations(points, 2):
    # print(p1, p2)
    vx, vy = (p2.x - p1.x, p2.y - p1.y)

    # 90度回転
    v1x, v1y = -vy, vx

    # 90度回転した先にある正方形
    p3 = Point(p1.x + v1x, p1.y + v1y)
    p4 = Point(p2.x + v1x, p2.y + v1y)
    if p3 in points and p4 in points:
        answer = max(answer, area(p1, p2))


print(answer)
