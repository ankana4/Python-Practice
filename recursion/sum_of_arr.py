#Sum of Array Elements II

#Approach - 1
def arraySum(arr):
    if len(arr) == 0:
        return 0
    ans=arr[0]+arraySum(arr[1:])
    return ans

arr=[10, 20, 30, 40]
print(arraySum(arr))

#Optimized approach
def SumHelper(arr, index):
    if index==len(arr):
        return 0
    
    ans=arr[index]+SumHelper(arr, index+1)
    return ans

def arraySum(arr):
    return SumHelper(arr, 0)

arr=[10, 20, 30, 40]
print(arraySum(arr))