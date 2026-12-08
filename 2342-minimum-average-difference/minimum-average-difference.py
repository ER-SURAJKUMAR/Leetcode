from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        ans_index = 0
        
        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)
            
            right_count = n - i - 1
            right_avg = (total_sum - left_sum) // right_count if right_count > 0 else 0
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                ans_index = i
                
        return ans_index