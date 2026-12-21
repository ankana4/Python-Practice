#2413. Smallest Even Multiple

#Brute-force approach
def smallestEvenMultiple(n):
    i=n
    while True:
        if i%2==0 and i%n==0:
            return i
        i+=1
n=6
print(smallestEvenMultiple(n))         

#Optimal approach
def smallestEvenMultiple(n):
    if n%2==0:
        return n
    else:
        return 2*n
n=5
print(smallestEvenMultiple(n))    