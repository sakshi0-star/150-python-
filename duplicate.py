class Solution:
   
 def duplicate(self,nums):
  hashset = set()
  for n in nums:
    if n in hashset:
        return True
    hashset.add(n)
    return False 
nums =[1,1,2,2,3]
result = Solution().duplicate(nums)
print(result)
 