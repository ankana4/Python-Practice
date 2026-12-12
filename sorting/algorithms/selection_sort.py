#Selection sort algorithm
#Time complexity - 0(n^2)

arr=[13, 46, 24, 52, 20, 9]
n=len(arr)

def selection_sort(arr):
    for i in range(0, n-1):
        min_index=i
        for j in range(i+1, n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

arr=arr=[13, 46, 24, 52, 20, 9]
print(selection_sort(arr))     
        