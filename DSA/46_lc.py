#46. Permutations

#First approach
def nextPermutations(nums):
    n=len(nums)
    index=-1
    
    for i in range(n-2, -1, -1):
        if nums[i]<nums[i+1]:
            index=i
            break
    if index==-1:
        nums.reverse()
        return
    for i in range(n-1, index, -1):
        if nums[i]>nums[index]:
            nums[i], nums[index] = nums[index], nums[i]
            break
    left=index+1
    right=n-1
    while left<right:
        nums[left], nums[right] = nums[right], nums[left]
        left+=1
        right-=1
    return nums

def permutations(nums):
    nums.sort()
    result=[]
    first=nums.copy()
    result.append(nums.copy())
    while True:
        nextPermutations(nums)
        if nums==first:
            break
        result.append(nums.copy())
    return result

nums=[1, 2, 3]
print(permutations(nums))    


#Second Approach
def generate_permutation(nums, index, result):
    n=len(nums)
    if index==n:
        result.append(nums.copy())
        return
    for i in range(index, n):
        nums[index], nums[i] = nums[i], nums[index]
        generate_permutation(nums, index+1, result)
        nums[index], nums[i] = nums[i], nums[index]
def permute(nums):
    result=[]
    generate_permutation(nums, 0, result)
    return result
nums=[1, 2, 3]
print(permute(nums))     
        