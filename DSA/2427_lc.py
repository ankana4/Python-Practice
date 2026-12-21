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
        