from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        intervals = []
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                intervals.append((l, r))

        intervals.sort()
        idx = 0
        m = len(intervals)
        covered = 0
        added = 0

        while covered < n:
            # Advance across any working bulbs that already cover `covered`
            progressed = False
            while idx < m and intervals[idx][0] <= covered:
                if intervals[idx][1] + 1 > covered:
                    covered = intervals[idx][1] + 1
                    progressed = True
                idx += 1

            if covered >= n:
                break

            if not progressed:
                # Place an additional bulb at j = min(n - 1, covered + 1),
                # which covers up to min(n - 1, covered + 2).
                j = min(n - 1, covered + 1)
                added += 1
                covered = min(n, j + 2)

        return added