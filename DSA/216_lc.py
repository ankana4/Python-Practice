#216. Combination Sum III

#Brute-force approach
def combinationSum(k, n):
    result=[]
    def solve(i, temp):
        if i>9:
            if len(temp)==k and sum(temp)==n:
                result.append(temp.copy())
            return 
        temp.append(i)
        solve(i+1, temp)
        temp.pop()
        solve(i+1, temp)
    solve(1, []) 
    return result
k=3
n=7
print(combinationSum(k, n))    
