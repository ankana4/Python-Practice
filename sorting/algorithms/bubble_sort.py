#Bubble Sort algorithm
#Worst and average time complexity - 0(n^2) and best is 0(n)
arr=[13, 46, 24, 52, 20, 9]
n=len(arr)

def bubble_sort(arr):
    for i in range(n-1, 0, -1):
        for j in range(0, i):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


arr=[13, 46, 24, 52, 20, 9]  
# print(bubble_sort(arr))      


#Optimized when array is already sorted
def bubble_sort_optimized(arr):
    for i in range(n-1, 0, -1):
        didSwapped=False
        for j in range(0, i):
            if arr[j]> arr[j+1]:
                arr[j], arr[j+1]=arr[j+1], arr[j]
                didSwapped=True
        if didSwapped==False:
            break
    return arr    
                
arr=[34, 56, 8, 12, 9, 22]
print(bubble_sort_optimized(arr))