'''
Sum of Manhattan distances between all pairs of points
'''
#Brute force approach
def distanceSum(x, y, n):
    sum=0
    for i in range(0, n):
        for j in range(i+1, n):
            sum+=abs(x[i]-x[j])+abs(y[i]-y[j])
    return sum

x = [ -1, 1, 3, 2 ]
y = [ 5, 6, 5, 3 ]       
n=len(x)
print(distanceSum(x, y, n))
 
 
#Approach 2: Sorting and prefix sum
def sumOfDistance(arr):
    arr.sort()
    total=0
    prefixSum=0
    
    for i in range(len(arr)):
        total+=i*arr[i]-prefixSum
        prefixSum+=arr[i]
    return total

points = [(-1, 5), (1, 6), (3, 5), (2, 3)]
x=[]
y=[]
for point in points:
    x.append(point[0])
    y.append(point[1])
result=sumOfDistance(x)+sumOfDistance(y)
print(result)        
            
