#Reverse a number
n = 12345
rev = 0
while n>0:
    last_digit = n%10
    rev = rev*10+last_digit
    n = n//10
print(rev)    


#reverse a number
def reverse(x):
    sign=-1 if x<0 else 1
    x=abs(x)
    result=0
    while x>0:
        digit=x%10
        x=x//10
        if result>(2**31-1-digit)//10:
            return 0
        result=result*10+digit
    return result
x=-321
print(reverse(x))    