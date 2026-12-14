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
        if arr[i]%2!=0:
            result.append(arr[i])
            
    arr[:] = result
    return arr         
                                                
arr=[5, 8, 3, 2, 9, 4, 1, 6]
print(seggregateEvenOdd(arr))
                                                                            
                                                                            
#One more better approach
def sorting_key(x):
    return (x%2, x)

def seggregateEvenOdd(arr):
    arr.sort(key=sorting_key)
    return arr                                                                            

arr=[12, 34, 45, 9, 8, 90, 3]
# print(seggregateEvenOdd(arr))
                    