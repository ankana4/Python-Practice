#567. Permutation in String


#Brute-force approach
from itertools import permutations
def checkInclusion(s1, s2):
    for p in permutations(s1):
        temp="".join(p)
        if temp in s2:
            return True
    return False
s1='ab'
s2='eidbaooo'  
print(checkInclusion(s1, s2))  

#Better brute-force approach - Sorting substrings
def checkInclusion(s1, s2):
    m=len(s1)
    n=len(s2)
    target=sorted(s1)
    for i in range(n-m+1):
        temp=s2[i:i+m]
        if sorted(temp)==target:
            return True
    return False

s1='ab'
s2='eidboaoo'  
print(checkInclusion(s1, s2))  