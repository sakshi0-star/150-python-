class Solution:
    def twosum(Self,nums,target):
        hashmap = {}
        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in hashmap:
              return [hashmap[complement],i]
            hashmap[nums[i]] =i
nums = [2,7,11,15]
target = 9
result = Solution().twosum(nums,target)
print(result)
