#Return the Largest Digit in a Number

def largestDigit(n):
    n=abs(n)
    if n==0:
        return 0
    largest=0
    while n>0:
        digit=n%10
        if digit>largest:
            largest=digit
        n=n//10
    return largest        

n = 58241
print(largestDigit(n))