#77. Combinations

def combine(n, k):
    result=[]
    def solve(i, temp):
        if i>n:
            if len(temp)==k:
                result.append(temp.copy())
            return
        temp.append(i)
        solve(i+1, temp)
        
        temp.pop()
        solve(i+1, temp)
    solve(1, [])
    return result

n=4
k=2
print(combine(n, k))    
            
#Optimal approach
def combine(n, k):
    result=[]
    temp=[]
    def backtrack(start):
        if len(temp)==k:
            result.append(temp.copy())
            return
        remaining=k-len(temp)
        for i in range(start, n-remaining+2):
            temp.append(i)
            backtrack(i+1)
            temp.pop()
    backtrack(1)
    return result
n=4
k=2
print(combine(n, k))        
                     