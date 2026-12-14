#Sort by Decreasing Frequency

#Brute force approach
def sortByFreq(arr):
    temp_dict={}
    for i in range(0, len(arr)):
        if arr[i] not in temp_dict:
            temp_dict[arr[i]]=1
        else:
            temp_dict[arr[i]]+=1
    temp=list(temp_dict.items())
    n=len(temp)
    for i in range(0, n-1):
        max_index=i
        for j in range(i+1, n):
            if temp[j][1]>temp[max_index][1]:
                max_index=j
            elif temp[j][1] == temp[max_index][1]:
                if temp[j][0]<temp[max_index][0]:
                    max_index=j
        temp[i], temp[max_index] = temp[max_index], temp[i]
    result=[]
    for k, v in temp:
        for i in range(v):
            result.append(k)
    return result
arr = [5, 5, 4, 6, 4]
print(sortByFreq(arr))     

#Optimal approach
def sortByFreq(arr):
    temp_dict={}
    for i in range(0, len(arr)):
        if arr[i] not in temp_dict:
            temp_dict[arr[i]] = 1
        else:
            temp_dict[arr[i]]+=1
    temp=list(temp_dict.items())
    temp.sort(key=lambda x: (-x[1], x[0]))
    result=[]
    for k, v in temp:
        for i in range(v):
            result.append(k)
    return result

arr=[9, 9, 9, 2, 5]
print(sortByFreq(arr))                                                  