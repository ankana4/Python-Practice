#Print n to 1 Without Loop

#brute-force approach
def printNos(n):
    if n==0:
        return 0

    print(n, end=" ")
    printNos(n-1)

n=5
print(printNos(n))    