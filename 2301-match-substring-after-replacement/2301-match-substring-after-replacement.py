from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                target = s[start + j]
                source = sub[j]
                if target != source and target not in allowed[source]:
                    matched = False
                    break
            if matched:
                return True

        return False