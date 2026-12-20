#1961. Check If String Is a Prefix of Array

#brute-force approach
def isprefixString(s, words):
    n=len(words)
    for k in range(1, n+1):
        prefix="".join(words[:k])
        if prefix==s:
            return True
    return False

s = "iloveleetcode"
words = ["i","love","leetcode","apples"]    
# print(isprefixString(s, words))

#Two-pointer approach
def isprefixString(s, words):
    i=0
    m=len(s)
    for word in words:
        for j in range(0, len(word)):
            if i==m or s[i]!=word[j]:
                return False
            i+=1
        if i==m:
            return True
    return False
        
s = "iamqueen"
words = ["i","am","queen","apples"]          
print(isprefixString(s, words))