#Even Odd Segregation and Sorting

#Brute-force approach
def seggregateEvenOdd(arr):
    n=len(arr)
    for i in range(0, n-1):
        min_index=i
        for j in range(i+1, n):
            if arr[j]<arr[min_index]:
                min_index=j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    
    result=[]
    for i in range(n):
        if arr[i]%2 == 0:
            result.append(arr[i])
    for i in range(n):
        if arr[i]%2 !=0:
            result.append(arr[i])
    arr[:] = result
    return arr

arr=[5, 8, 3, 2, 9, 4, 1, 6]
print(seggregateEvenOdd(arr))
                            
                         
#Better approach
def seggregateEvenOdd(arr):
    n=len(arr)
    arr.sort()
    result=[]
    for i in range(0, n):
        if arr[i]%2==0:
            result.append(arr[i])
    for i in range(0, n):
        if arr[i]%2==0:
            result.append(arr[i])
            
    arr[:] = result
    return arr         
                                                
arr=[5, 8, 3, 2, 9, 4, 1, 6]
print(seggregateEvenOdd(arr))
                                                                            