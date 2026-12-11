class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # prefix[i] = minimum length of prefix of t needed to match s[:i]
        prefix = [m + 1] * (n + 1)
        prefix[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                prefix[i + 1] = j + 1
                j += 1
            else:
                break

        # If s is already a subsequence of t (0 replacements needed)
        if prefix[n] <= m:
            return True

        # suffix[i] = largest index in t such that s[i:] matches t[suffix[i]:]
        suffix = [-1] * (n + 1)
        suffix[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suffix[i] = j
                j -= 1
            else:
                break

        # Try replacing s[i] with any character, leaving s[:i] and s[i+1:] matched
        for i in range(n):
            left_end = prefix[i]      # next available index in t after matching s[:i]
            right_start = suffix[i + 1]  # starting index in t for matching s[i+1:]
            if left_end <= m and right_start != -1 and left_end < right_start:
                return True

        return False