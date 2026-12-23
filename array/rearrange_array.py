#Rearrange Array Alternately

#Two-pointer approach
def rearrangeArray(arr):
    left=0
    right=len(arr)-1
    result=[]
    while left<=right:
        result.append(arr[right])
        right-=1
        if left<=right:
            result.append(arr[left])
            left+=1
    return result

arr=[1, 2, 3, 4, 5, 6]
print(rearrangeArray(arr))          