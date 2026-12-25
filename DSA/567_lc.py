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