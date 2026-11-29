#35. Search Insert Position

def searchPos(nums, target):
    low=0
    high=len(nums)-1
    ans=len(nums)

    while low<=high:
        mid=(low+high)//2
        if nums[mid]==target:
            return mid
        elif nums[mid]>=target:
            ans=mid
            high=mid-1
        else:
            low=mid+1

    return ans                

nums=[1, 2, 5, 6]
target=6
print(searchPos(nums, target))
