#231. Power of Two

#Approach - bit manipulation
def isPowerOfTwo(n):
    if n<=0:
        return False
    return (n&(n-1))==0

n=1
print(isPowerOfTwo(n))