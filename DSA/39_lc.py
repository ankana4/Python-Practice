#39. Combination Sum

def combinationSum(candidates, target):
    result=[]
    def solve(i, temp, target):
        if target==0:
            result.append(temp.copy())
            return
        if i==len(candidates) or target<0:
            return
        temp.append(candidates[i])
        solve(i, temp, target-candidates[i])
        
        temp.pop()
        solve(i+1, temp, target)
    solve(0, [], target)
    return result    

candidates=[2,3,6,7]
target=7
print(combinationSum(candidates, target))