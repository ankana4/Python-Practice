#47. Permutations II

def permuteUnique(nums):
        result=[]
        nums.sort()
        visited=[False]*len(nums)
        def solve(temp):
            if len(temp)==len(nums):
                result.append(temp.copy())
                return
            for i in range(len(nums)):
                if visited[i]:
                    continue
                if i>0 and nums[i]==nums[i-1] and not visited[i-1]:
                    continue
                temp.append(nums[i])
                visited[i]=True
                solve(temp)   

                temp.pop()
                visited[i]=False

        solve([])
        return result

nums=[1, 1, 2]
print(permuteUnique(nums))    