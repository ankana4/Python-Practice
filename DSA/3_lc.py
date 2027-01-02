#3. Longest Substring Without Repeating Characters

#Brute-force approach
def lengthOfLongestSubstring(s):
    n=len(s)
    maxi=0
    for i in range(0, n):
        seen=set()
        for j in range(i, n):
            if s[j] in seen:
                break
            seen.add(s[j])
            maxi=max(maxi, j-i+1)
    return maxi
s="abcabcbba"
print(lengthOfLongestSubstring(s))
         