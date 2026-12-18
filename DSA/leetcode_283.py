nums = [0,1,0,3,12]

temp_list = []
for i in range(0, len(nums)):
    if nums[i] != 0:
        temp_list.append(nums[i])  #[1, 3, 12]
    
avg_len = len(nums) - len(temp_list) #2
for j in range(0, avg_len):
    temp_list.append(0)
nums[:] = temp_list
print(nums) 

#Optimal approach-two pointers
def moveZeroes(nums):
    n=len(nums)
    j=-1
    for i in range(0, n):
        if nums[i]==0:
            j=i
            break
    if j!=-1:
        for i in range(j+1, n):
            if nums[i]!=0:
                nums[i], nums[j] = nums[j], nums[i]
                j+=1
    return nums
nums=[1, 0, 2, 3, 0, 4, 0, 0, 6, 9]
print(moveZeroes(nums=nums))            
                