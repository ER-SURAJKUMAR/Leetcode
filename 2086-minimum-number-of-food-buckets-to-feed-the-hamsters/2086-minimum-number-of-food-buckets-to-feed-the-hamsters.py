class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == "H":
                # Prefer placing a bucket at i + 1 so it can also feed hamsters[i + 2]
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    # Skip i + 1 (bucket) and i + 2 (if 'H', already fed by bucket at i + 1)
                    i += 3
                    continue
                # Otherwise, place a bucket at i - 1 if empty
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    buckets += 1
                # Neither side is empty; this hamster cannot be fed
                else:
                    return -1
            i += 1

        return buckets