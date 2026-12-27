#4154. Permutation Difference Between Two Strings II
def findPermutationDifference(s, t):
    result=0
    n=len(s)
    visited=[False]*n
    for i in range(n):
        for j in range(n):
            if s[i]==t[j] and not visited[j]:
                result+=abs(i-j)
                visited[j]=True
                break
    return result
s='aabb'
t='bbaa'
print(findPermutationDifference(s, t))        