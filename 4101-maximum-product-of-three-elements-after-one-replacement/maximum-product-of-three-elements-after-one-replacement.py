from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    # Find the two largest absolute values in a single pass
    max1 = max2 = 0
    for num in nums:
      abs_num = abs(num)
      if abs_num > max1:
        max2 = max1
        max1 = abs_num
      elif abs_num > max2:
        max2 = abs_num

    # Multiply by 10^5 (choosing +10^5 or -10^5 to ensure a non-negative product)
    return max1 * max2 * 100000