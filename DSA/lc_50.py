#50. Pow(x, n)

#Brute force appraoch
def myPow(x, n):
    if n==0:
        return 1
    if n<0:
        return myPow(1/x, -n)
    return x*myPow(x, n-1)
x=2 
n=5
print(myPow(x, n))