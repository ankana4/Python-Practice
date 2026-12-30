'''
Starting with a 1-indexed array of zeros and a list of operations, 
for each operation add a value to each array element between two given indices, inclusive. 
Once all operations have been performed, return the maximum value in the array.
'''
#brute-force approach
def arrayManipulation(n, queries):
    arr=[0]*n
    for a, b, k in queries:
        for i in range(a-1, b):
            arr[i]+=k
    return max(arr)
n=5
queries=[[1, 2, 100], [2, 5, 100], [3, 4, 100]]     
print(arrayManipulation(n, queries)) 

#Optimal approach - array and prefixsum
def arrayManipulation(n, queries):
    diff=[0]*(n+1)
    for a, b, k in queries:
        diff[a-1]+=k
        diff[b]-=k
    current=0
    maxi=0
    for i in range(n):
        current+=diff[i]
        maxi=max(maxi, current)
    return maxi
n=10
queries=[[1, 5, 3], [4, 8, 7], [6, 9, 1]]
print(arrayManipulation(n, queries))        