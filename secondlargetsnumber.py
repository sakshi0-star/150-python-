class Solution:
    def secondlargestnumber(self,arr):

        First = second = float('-inf')
        for num in arr:
            if num> First:
                second = First
                First = num
            elif num>second and num != First:
                second = num
        print(second)
arr = [ 10,20,4,45,90]
result = Solution().secondlargestnumber(arr)
print(result)
            
