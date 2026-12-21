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