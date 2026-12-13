#Count Inversions

#Brute-force appraoch
def inversionCount(arr):
    countOfInversion=0
    n=len(arr)
    for i in range(0, n-1):
        for j in range(i+1, n):
            if arr[i]>arr[j]:
                countOfInversion+=1
    return(countOfInversion)

arr=[2, 4, 1, 3, 5]
print(inversionCount(arr))            

#Optimized approach using merge sort

def merge(arr, left, mid, right):
    left_part=[]
    right_part=[]
    count=0
    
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
            count+=len(left_part)-left_index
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
    return count
    
def merge_sort_helper(arr, left, right):
    count=0
    if left>=right:
        return 0
    mid=left+(right-left)//2 
    
    count+=merge_sort_helper(arr, left, mid)
    count+=merge_sort_helper(arr, mid+1, right)
    count+=merge(arr, left, mid, right)
    return count
    
def inversionCount(arr):
    n=len(arr)
    return merge_sort_helper(arr, 0, n-1)


arr=[2, 4, 1, 3, 5]
answer=inversionCount(arr)
print(answer)                   