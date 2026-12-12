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