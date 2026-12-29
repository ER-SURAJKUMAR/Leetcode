from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # prereq[v] = bitmask of all nodes that must come before v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur_profit = dp[mask]
            if cur_profit == NEG_INF:
                continue

            pos = mask.bit_count() + 1
            for u in range(n):
                bit = 1 << u
                if not (mask & bit) and (prereq[u] & mask) == prereq[u]:
                    next_mask = mask | bit
                    candidate = cur_profit + score[u] * pos
                    if candidate > dp[next_mask]:
                        dp[next_mask] = candidate

        return dp[size - 1]