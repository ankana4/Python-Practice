#936. Recursive Bubble Sort
def _bubble(nums, i, j):
    if j>=i:
        return 
    if nums[j]>nums[j+1]:
        nums[j], nums[j+1]=nums[j+1], nums[j]
    _bubble(nums, i, j+1)    

def _solve(nums, i):
    if i<=0:
        return 
    _bubble(nums, i, 0)
    _solve(nums, i-1)

def bubble_sort(nums):
    n=len(nums)
    _solve(nums, n-1)
    return nums

nums=[3, 2, 5, 4, 7]
print(bubble_sort(nums=nums))