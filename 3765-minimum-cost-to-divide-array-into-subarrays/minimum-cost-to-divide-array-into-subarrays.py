from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)

    # Compute prefix sums for nums and cost
    pref_nums = [0] * (n + 1)
    pref_cost = [0] * (n + 1)
    for i in range(n):
      pref_nums[i + 1] = pref_nums[i] + nums[i]
      pref_cost[i + 1] = pref_cost[i] + cost[i]

    total_cost = pref_cost[n]

    # dp[i] = minimum cost to divide nums[0..i-1]
    # Contribution technique: starting a new subarray at index l adds
    # k * (cost[l] + ... + cost[n-1]) to the total cost, which replaces
    # the need to track the subarray index i.
    dp = [float('inf')] * (n + 1)
    dp[0] = 0

    for r in range(n):
      for l in range(r + 1):
        subarray_cost = pref_cost[r + 1] - pref_cost[l]
        suffix_cost = total_cost - pref_cost[l]
        curr = dp[l] + pref_nums[r + 1] * subarray_cost + k * suffix_cost
        if curr < dp[r + 1]:
          dp[r + 1] = curr

    return dp[n]