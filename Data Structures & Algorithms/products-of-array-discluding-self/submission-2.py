class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = [1] * len(nums)
        ans = [1] * len(nums)
        
        curr = 1

        for i in range(1, len(nums)):
            curr *= nums[i - 1]
            prefix[i] = curr
        
     
        
        curr = 1
        for i in range(len(nums) - 1, -1, -1):
            if i + 1 < len(nums):
                curr *= nums[i + 1]
            ans[i] = curr * prefix[i]
        
        return ans