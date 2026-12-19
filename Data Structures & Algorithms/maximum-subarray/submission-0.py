class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        curr, ans = 0, nums[0]

        for n in nums:
            if curr < 0:
                curr = 0
            curr += n

            ans = max(ans, curr)
        return ans

        