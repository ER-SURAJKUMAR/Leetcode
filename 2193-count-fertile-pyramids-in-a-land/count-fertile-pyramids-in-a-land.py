from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_regular(mat: List[List[int]]) -> int:
            m, n = len(mat), len(mat[0])
            # Copy grid to use as our DP table
            dp = [row[:] for row in mat]
            total = 0
            
            # Traverse bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1 and dp[r + 1][c] > 0:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        # A pyramid of max height h yields (h - 1) valid plots (height >= 2)
                        total += dp[r][c] - 1
            return total

        # Count regular pyramids + inverse pyramids (by flipping the grid vertically)
        return count_regular(grid) + count_regular(grid[::-1])