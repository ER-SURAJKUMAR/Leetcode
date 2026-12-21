from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_lengths(s: str, idx: int):
            lengths = []
            val = 0
            for j in range(idx, min(len(s), idx + 3)):
                if not s[j].isdigit():
                    break
                val = val * 10 + int(s[j])
                lengths.append((val, j + 1))
            return lengths

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            # diff > 0: s1 has `diff` unmatched wildcard chars ahead of s2
            # diff < 0: s2 has `-diff` unmatched wildcard chars ahead of s1
            if i == n1 and j == n2:
                return diff == 0

            # Consume wildcard balance on s1's side (diff < 0 means s2 owes chars to s1)
            if i < n1 and diff < 0 and not s1[i].isdigit():
                return dp(i + 1, j, diff + 1)

            # Consume wildcard balance on s2's side (diff > 0 means s1 owes chars to s2)
            if j < n2 and diff > 0 and not s2[j].isdigit():
                return dp(i, j + 1, diff - 1)

            # Both at literal letters with no pending wildcard balance
            if diff == 0:
                if i < n1 and j < n2 and not s1[i].isdigit() and not s2[j].isdigit():
                    return s1[i] == s2[j] and dp(i + 1, j + 1, 0)

            # Expand digit tokens in s1
            if i < n1 and s1[i].isdigit():
                for length, next_i in get_lengths(s1, i):
                    if dp(next_i, j, diff + length):
                        return True

            # Expand digit tokens in s2
            if j < n2 and s2[j].isdigit():
                for length, next_j in get_lengths(s2, j):
                    if dp(i, next_j, diff - length):
                        return True

            return False

        return dp(0, 0, 0)