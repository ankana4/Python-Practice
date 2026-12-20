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
print(isprefixString(s, words))