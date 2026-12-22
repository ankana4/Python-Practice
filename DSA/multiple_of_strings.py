#Multiply Two Strings

#Brute force approch
def multipleStrings(s1, s2):
    s1=int(s1)
    s2=int(s2)
    product=1
    product=str((s1*s2))
    return product
s1=12
s2=11
print(multipleStrings(s1, s2))

#Better approach
def multipleString(s1, s2):
    negative=False
    if s1=="-":
        negative=True
        s1=s1[1:]
    if s2=="-":
        negative=True
        s2=s2[1:]
    m=len(s1)
    n=len(s2)    
    result=[0]*(m+n)     
    for i in range(m-1, -1, -1):
        for j in range(n-1, -1, -1):
            digit1=ord(s1[i])-ord("0")
            digit2=ord(s2[j])-ord("0")
            product=digit1*digit2+result[i+j+1]
            result[i+j+1]=product%10
            result[i+j]+=product//10
    ans=""
    for digit in result:
        if ans=="" and digit==0:
            continue
        ans+=chr(digit+ord("0"))
    if ans=="":
        return "0"
    if negative:
        return "-"+ans 
    return ans

s1=123
s2=45
print(multipleStrings(s1, s2))         