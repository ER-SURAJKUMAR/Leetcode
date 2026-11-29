from typing import List

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1


class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        dsu = DSU(n)
        result = []

        for u, v in requests:
            root_u, root_v = dsu.find(u), dsu.find(v)

            if root_u == root_v:
                result.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x, root_y = dsu.find(x), dsu.find(y)
                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    can_connect = False
                    break

            if can_connect:
                dsu.union(root_u, root_v)
            result.append(can_connect)

        return result