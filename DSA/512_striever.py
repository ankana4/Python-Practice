#512. Leaders in an Array

#Brute-force approach
def leaders(nums):
    n=len(nums)
    result=[]
    for i in range(n):
        isleader=True
        for j in range(i+1, n):
            if nums[j]>=nums[i]:
                isleader=False
                break
        if isleader:
            result.append(nums[i])
    return result           
 
nums = [16, 17, 4, 3, 5, 2]    
print(leaders(nums))       