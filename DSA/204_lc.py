#204. Count Primes

#Optimal approach-sieve of eratosthenes
def countPrimes(n):
    if n<=2:
        return 0
    isPrime=[True]*n
    isPrime[0]=isPrime[1]=False
    i=2
    while i*i<n:
        if isPrime[i]:
            for j in range(i*i, n, i):
                isPrime[j]=False
        i+=1
    return sum(isPrime)
n=10
print(countPrimes(n))            