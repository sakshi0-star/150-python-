class Solution:
    def dailyTemperatures(self,temperatures):
     stack = []  # store indices
     res = [0] * len(temperatures)
    
     for i in range(len(temperatures)):
        while stack and temperatures[i] > temperatures[stack[-1]]:
            prev = stack.pop()
            res[prev] = i - prev
        stack.append(i)
    
     return res
temperatures = [1,2,3,4]
result = Solution().dailyTemperatures(temperatures)
print(result)