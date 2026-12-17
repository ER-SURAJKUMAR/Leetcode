class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest arithmetic subarray ending at i
        # left_diff[i]: common difference of that subarray (None if length == 1)
        left = [1] * n
        left_diff: list[int | None] = [None] * n
        left[1] = 2
        left_diff[1] = nums[1] - nums[0]

        for i in range(2, n):
            d = nums[i] - nums[i - 1]
            if d == left_diff[i - 1]:
                left[i] = left[i - 1] + 1
                left_diff[i] = d
            else:
                left[i] = 2
                left_diff[i] = d

        # right[i]: length of longest arithmetic subarray starting at i
        # right_diff[i]: common difference of that subarray (None if length == 1)
        right = [1] * n
        right_diff: list[int | None] = [None] * n
        right[n - 2] = 2
        right_diff[n - 2] = nums[n - 1] - nums[n - 2]

        for i in range(n - 3, -1, -1):
            d = nums[i + 1] - nums[i]
            if d == right_diff[i + 1]:
                right[i] = right[i + 1] + 1
                right_diff[i] = d
            else:
                right[i] = 2
                right_diff[i] = d

        # Baseline: longest existing arithmetic subarray without changes
        ans = max(max(left), max(right))

        for i in range(n):
            # Change nums[i] to extend left subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Change nums[i] to extend right subarray starting at i + 1
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Bridge across i between nums[i - 1] and nums[i + 1]
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2

                    # Left contribution ending at i - 1 with common difference d
                    l_len = left[i - 1] if (i - 1 == 0 or left_diff[i - 1] == d) else 1
                    # Right contribution starting at i + 1 with common difference d
                    r_len = right[i + 1] if (i + 1 == n - 1 or right_diff[i + 1] == d) else 1

                    # +1 for the modified element nums[i] itself
                    ans = max(ans, l_len + r_len + 1)

        return ans