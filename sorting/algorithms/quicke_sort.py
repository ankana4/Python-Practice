#Quick sort algorithm

def _solve(arr, low, high):
    if low>=high:
        return
    pivotIndex=_partioningArray(arr, low, high)
    _solve(arr, low, pivotIndex-1)
    _solve(arr, pivotIndex+1, high)

def _partioningArray(arr, low, high):
    pivot=arr[high]
    smallerIndex=low-1
    
    for current in range(low, high):
        if arr[current]<pivot:
            smallerIndex+=1
            arr[smallerIndex], arr[current]=arr[current], arr[smallerIndex]
    arr[smallerIndex+1], arr[high] = arr[high], arr[smallerIndex+1]
    return smallerIndex+1

def quick_sort(arr):
    n=len(arr)
    _solve(arr, 0, n-1)
    return arr

arr=[10, 7, 8, 9, 1, 5]
print(quick_sort(arr))        












