#Insertion sort algorithm
#Time complexity for worst and average -> 0(n^2) and best is 0(n)

arr=[14, 9, 15, 12, 6, 8, 13]
n=len(arr)

def insertion_sort(arr):
    for i in range(1, n):
        j=i
        while j>0 and arr[j-1]>arr[j]:
            arr[j], arr[j-1]=arr[j-1], arr[j]
            j-=1
    return arr


arr=[14, 9, 15, 12, 6, 8, 13]
print(insertion_sort(arr))  