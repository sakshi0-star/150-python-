def subarraySum(nums, k):
    prefix_sum = 0
    count = 0
    hashmap = {0: 1}   # very important step

    for num in nums:
        prefix_sum += num
        
        if prefix_sum - k in hashmap:
            count += hashmap[prefix_sum - k]
        
        hashmap[prefix_sum] = hashmap.get(prefix_sum, 0) + 1
    
    return count
nums = [1,2,3,4,5]
k=3
print(subarraySum(nums,k))

