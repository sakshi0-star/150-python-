
arr = [1,2,4,5,6]
n = len(arr)+1
total_Sum = n* (n+1)//2
arr_sum = sum(arr)
missing = total_Sum-arr_sum
print(missing)