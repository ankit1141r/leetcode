class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [1] * len(nums)
        
        for right in range(len(nums)):
            for left in range(right):
                if nums[left] < nums[right]:
                    dp[right] = max(dp[right], dp[left] + 1)
                    
        return max(dp)