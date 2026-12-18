#268. Missing Number

def missingNumber(nums):
    n=len(nums)
    expecetdSum=n*(n+1)//2
    actualSum=sum(nums)
    return expecetdSum-actualSum
n=[9,6,4,2,3,5,7,0,1]
print(missingNumber(n))