#Reverse a String I

def reverseAString(s):
    if len(s)==0 or len(s)==1:
        return s
    ans=reverseAString(s[1:])+s[0]
    return ans
s="hello"
print(reverseAString(s))