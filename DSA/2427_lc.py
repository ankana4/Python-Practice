#2427. Number of Common Factors

#Brute-force approach
def commonFactor(a, b):
    c=0
    for i in range(1, min(a, b)+1):
        if a%i==0 and b%i==0:
            c+=1
    return c
a=12
b=6
print(commonFactor(a, b))        

#Optimal approach
from math import gcd
def commonFactor(a, b):
    g=gcd(a, b)
    c=0
    for i in range(1, g+1):
        if g%i==0:
            c+=1
    return c
a=25
b=30
print(commonFactor(a, b))        
    