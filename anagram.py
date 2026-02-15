class Solution:
    def isAnagram(self,s,t):
        return sorted(s)== sorted(t)
s = "SAKSHI"
t = "IHSKAS"
result = Solution().isAnagram(s,t)
print(result)