class Solution:
    def canJump(self,nums):
        maxreach =0 

        for i in range(len(nums)):
            if i > maxreach:
                return False
            maxreach = max(maxreach,i+nums[i])
        return True
nums = [ 2,3,1,1,4]
result = Solution().canJump(nums)
print(result)