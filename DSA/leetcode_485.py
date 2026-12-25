#485. Max Consecutive Ones

def findmaximumConsecutives(nums):
    count=0
    maxi=0
    n=len(nums)
    for i in range(0, n):
        if nums[i]==1:
            count+=1
            maxi=max(maxi, count)
        else:
            count=0
    return count

nums = [1,1,0,1,1,1]
print(findmaximumConsecutives(nums=nums))        