from typing import List


class Solution:

    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_subarray_extrema(is_max: bool) -> int:
            total = 0
            stack = []  # stores indices

            # Iterate to n inclusive to flush remaining elements in the stack
            for i in range(n + 1):
                while stack and (
                    i == n
                    or (
                        nums[stack[-1]] < nums[i]
                        if is_max
                        else nums[stack[-1]] > nums[i]
                    )
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i

                    count = (mid - left) * (right - mid)
                    total += nums[mid] * count
                stack.append(i)

            return total

        return sum_subarray_extrema(is_max=True) - sum_subarray_extrema(
            is_max=False
        )