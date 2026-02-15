class Solution(object):
    def isPalindrome(Self,s):
        s = " ".join(ch.lower() for ch in s if ch.isalnum())
        return s == s[::-1]
    
s = "Madam"
result = Solution().isPalindrome(s)
print(result)

    