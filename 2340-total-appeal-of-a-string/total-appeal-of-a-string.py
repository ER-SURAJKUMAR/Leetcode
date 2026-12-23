class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_pos = {}
        total_appeal = 0

        for i, ch in enumerate(s):
            prev = last_pos.get(ch, -1)
            total_appeal += (i - prev) * (n - i)
            last_pos[ch] = i

        return total_appeal