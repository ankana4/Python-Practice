#Merge sort algorithm

def merge(arr, left, mid, right):
    left_part=[]
    right_part=[]
    
    for index in range(left, mid+1):
        left_part.append(arr[index])
    for index in range(mid+1, right+1):
        right_part.append(arr[index])
    
    left_index=0
    right_index=0        
    temp_index=left
    
    while left_index<len(left_part) and right_index<len(right_part):
        if left_part[left_index]<=right_part[right_index]:
            arr[temp_index] = left_part[left_index]
            left_index+=1
        else:
            arr[temp_index]=right_part[right_index]
            right_index+=1
        temp_index+=1
    
    while left_index<len(left_part):
        arr[temp_index]=left_part[left_index]
        left_index+=1
        temp_index+=1
    
    while right_index<len(right_part):
        arr[temp_index]=right_part[right_index]
        right_index+=1
        temp_index+=1
    
def merge_sort_helper(arr, left, right):
    if left>=right:
        return
    mid=left+(right-left)//2 
    
    merge_sort_helper(arr, left, mid)
    merge_sort_helper(arr, mid+1, right)
    merge(arr, left, mid, right)
    
def merge_sort(arr):
    n=len(arr)
    if n<2:
        return arr
    merge_sort_helper(arr, 0, n-1)
    return arr

arr=[3, 2, 4, 1, 3]
answer=merge_sort(arr)
print(answer)                   