class Solution:
    def longestcommonprefix(self,strs):
        if not strs:
            return " "
        for i in range(len(strs)):
            ch = strs[0][i]
            for word in strs [1:]:
                if i  == len(word) or word [i]!= ch:
                    return strs [0][:i]
        return strs[0]
strs = ["flower","flow","flight"]
result = Solution().longestcommonprefix(strs)
print(result)