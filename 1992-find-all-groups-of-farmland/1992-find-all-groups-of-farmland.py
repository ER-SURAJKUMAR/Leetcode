from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        result: List[List[int]] = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    # Top-left corner
                    r1, c1 = r, c

                    # Extend right to find bottom-right column c2
                    c2 = c1
                    while c2 + 1 < cols and land[r1][c2 + 1] == 1:
                        c2 += 1

                    # Extend down to find bottom-right row r2
                    r2 = r1
                    while r2 + 1 < rows and land[r2 + 1][c1] == 1:
                        r2 += 1

                    # Mark all cells in this rectangular group as visited (0)
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            land[i][j] = 0

                    result.append([r1, c1, r2, c2])

        return result