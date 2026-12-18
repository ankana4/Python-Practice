#231. Power of Two

#Approach - bit manipulation
def isPowerOfTwo(n):
    if n<=0:
        return False
    return (n&(n-1))==0

n=1
# print(isPowerOfTwo(n))

#Approach - Recursion
def isPowerOfTwo(n):
    if n<=0:
        return False
    if n==1:
        return True
    if n%2 !=0:
        return False
    return isPowerOfTwo(n//2)

n=16
print(isPowerOfTwo(n))