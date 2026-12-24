class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_line(houses):
            n = len(houses)
            dp = [0] * (n + 2)

            for i in range(2, n + 2):
                dp[i] = max(dp[i-2] + houses[i-2], dp[i-1])

            return dp[-1]

        return max(rob_line(nums[:-1]), rob_line(nums[1:]))

