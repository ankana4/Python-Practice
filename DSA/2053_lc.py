#2053. Kth Distinct String in an Array

def kthDistinct(arr, k):
    temp_dict={}
    for i in arr:
        if i not in temp_dict:
            temp_dict[i]=1
        else:
            temp_dict[i]+=1
    for t, v in temp_dict.items():
        if v==1:
            k-=1
            if k==0:
                return t
    return "" 

arr=["d","b","c","b","c","a"]
k=2
print(kthDistinct(arr, k))                   