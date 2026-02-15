class Solution:
    def majorityelement(self, nums):
        freq = {}
        n = len(nums)

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

            if freq[num] > n // 2:
                return num

nums = [1,2,3,1,2,3]
result = Solution().majorityelement(nums)
print(result)