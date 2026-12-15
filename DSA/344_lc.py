#344. Reverse String

#Use two-pointer approach
def reverseString(s):
    left=0
    right=len(s)-1
    
    while left<right:
        s[left], s[right] = s[right], s[left]
        left+=1
        right-=1
    return s

s=["H","a","a","n","a"]
print(reverseString(s))        