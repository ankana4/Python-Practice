#169. Majority Element

def majorityElement(nums):
    n=len(nums)
    temp_dict={}
    for i in nums:
        if i not in temp_dict:
            temp_dict[i]=1
        else:
            temp_dict[i]+=1
    for k, v in temp_dict.items():
        if v>n/2:
            return k
nums = [2,2,1,1,1,2,2]   
print(majorityElement(nums))                
        