#278. First Bad Version
def isBadVersion(version):
    return version>=4

def firstBadVersion(n):
    low=1
    high=n
    while low<high:
        mid=(low+high)//2
        if isBadVersion(mid):
            high=mid
        else:
            low=mid+1
    return low            

print(firstBadVersion(7))