#31. Next Permutation

#Brute-force approach
from itertools import permutations

def nextPermutations(nums):
    all_permutations = list(set(permutations))
    all_permutations.sort()
    n=len(all_permutations)
    
    for i in range(0, n):
        if all_permutations[i]==tuple(nums):
            if i==n-1:
                nums[:]=all_permutations[0]
            else:
                nums[:]=all_permutations[i+1]
            break
        
                 