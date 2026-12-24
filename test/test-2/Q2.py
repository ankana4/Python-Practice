#Sherlock and Array

#brute-force approach
def balancedSum(arr):
    n=len(arr)
    for i in range(0, n):
        leftSum=0
        rightSum=0
        for j in range(0, i):
            leftSum+=arr[j]
        for j in range(i+1, n):
            rightSum+=arr[j]
        if leftSum==rightSum:
            return "YES"
    return "NO"
arr=[1, 1, 4, 1, 1]
print(balancedSum(arr))            