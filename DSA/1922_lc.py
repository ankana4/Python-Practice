#1922. Count Good 

#Brute-force approach
def countGoodNumbers(n):
    mod=10**9+7
    ans=1
    
    for i in range(0, n):
        if i%2==0:
            ans=(ans*5)%mod
        else:
            ans=(ans*4)%mod
    return ans

n=4
print(countGoodNumbers(n))        
             