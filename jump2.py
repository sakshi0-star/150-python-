class Solution:
    def jump2(self, nums):
        jump = 0
        currentEnd = 0
        farthest = 0

        # We don't need to jump from the last index
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            # When we reach the end of current jump range
            if i == currentEnd:
                jump += 1
                currentEnd = farthest

        return jump


# Test
nums = [2, 3, 1, 1, 4]
result = Solution().jump2(nums)
print(result)
