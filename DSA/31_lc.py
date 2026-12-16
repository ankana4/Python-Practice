#31. Next Permutation

#Brute-force approach
from itertools import permutations

def nextPermutations(nums):
    all_permutations = list(set(permutations))
    all_permutations.sort()
    n=len(all_permutations)
    
    for i in range(0, n):
        if all_permutations[i]==tuple(nums):
            if i==n-1:
                nums[:]=all_permutations[0]
            else:
                nums[:]=all_permutations[i+1]
            break
        
#using two-ponters and greedy algorithm approach
def nextPermutation(nums):
    index=-1
    n=len(nums)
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
nums=[2, 1, 5, 4, 3, 0, 0]
print(nextPermutation(nums))        
            