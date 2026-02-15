class Solution:
    def lengthoflastword(self,s):
        return len(s.strip().split()[-1])
s = " A bird is Flying "
result = Solution().lengthoflastword(s)
print(result)
