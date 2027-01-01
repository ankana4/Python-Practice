#1201. Ugly Number III

#brute-force approach
def nthUglyNumber(n, a, b, c):
    count=0
    num=0
    while count<n:
        num+=1
        if num%a==0 or num%b==0 or num%c==0:
            count+=1
    return num
n=5
a=2
b=3
c=5
print(nthUglyNumber(n, a, b, c))        