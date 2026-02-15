class Soltion:
    def removeElemenet(self,nums,vals):
        k =0 
        for i in range(len(nums)):
            if nums[i]!= vals:
                nums[k] == nums[i]
                k+=1
            return k 
nums = [ 3,2,2,3]
vals = 3
result= Soltion().removeElemenet(nums,vals)
print(result)