#33. Search in Rotated Sorted Array
'''
Given an integer array nums, sorted in ascending order (with distinct values) and a target value k. 
The array is rotated at some pivot point that is unknown. 
Find the index at which k is present and if k is not present return -1.
'''

def search(arr, target):
    n=len(arr)
    low=0
    high=n-1
    
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            return mid
        if arr[low]<=arr[mid]:
            if arr[low]<=target and target<arr[mid]:
                high=mid-1
            else:
                low=mid+1
        else:
            if arr[mid]<target <=arr[high]:
                low=mid+1
            else:
                high=mid-1
    return -1
arr=[4,5,6,7,0,1,2]
target=0                     
print(search(arr, target))            
                                    

        
    