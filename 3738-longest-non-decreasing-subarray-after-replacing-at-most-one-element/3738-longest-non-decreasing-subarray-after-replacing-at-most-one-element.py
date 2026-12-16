class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            prev_len = left[i - 1] if i > 0 else 0
            next_len = right[i + 1] if i + 1 < n else 0

            # Extend either the left run or the right run by replacing nums[i]
            ans = max(ans, prev_len + 1, next_len + 1)

            # Bridge left and right runs if nums[i] can be chosen in [nums[i-1], nums[i+1]]
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, prev_len + 1 + next_len)

        return ans