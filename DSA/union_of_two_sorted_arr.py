#Union of Two Sorted Arrays

arr1 = [1,2,3,4,5]
arr2 = [2,3,4,4,5]
seen = set()
for i in arr1:
    seen.add(i)
for i in arr2:
    seen.add(i)
print(sorted(seen))       

#Another approach using set()
st = set(arr1) | set(arr2)
print(sorted(st))

#Two-pointer approach
# m = len(arr1)
# n = len(arr2)
# i,j=0,0

# union_list=[]
# while i<m and j<n:
#     if arr1[i]<arr2[j]:
#         if not union_list or union_list[-1] != arr1[i]:
#             union_list.append(arr1[i])
#         i+=1
        
#     elif arr2[j]<arr1[i]:
#         if not union_list or union_list[-1] != arr2[j]:
#             union_list.append(arr2[j])
#         j+=1    
    
#     else:
#         if not union_list or union_list[-1] != arr1[i]:
#             union_list.append(arr1[i])
#         i+=1
#         j+=1    
# while i<m:
#     if not union_list or union_list[-1] != arr1[i]:
#             union_list.append(arr1[i])
#     i+=1
# while j<n:
#     if not union_list or union_list[-1] != arr2[j]:
#                 union_list.append(arr2[j])
#     j+=1

# print(union_list)    
                            
def unionLists(arr1, arr2):
    m=len(arr1)
    n=len(arr2)
    i, j=0, 0
    unionList=[]
    while i<m and j<n:
        if arr1[i]<arr2[j]:
            if not unionList or unionList[-1]!=arr1[i]:
                unionList.append(arr1[i])
            i+=1
        elif arr2[j]<arr1[i]:
            if not unionList or unionList[-1]!=arr2[j]:
                unionList.append(arr2[j])
            j+=1
        else:
            if not unionList or unionList[-1]!=arr1[i]:
                unionList.append(arr1[i])
            i+=1
            j+=1
    while i<m:
        if not unionList or unionList[-1]!=arr1[i]:
            unionList.append(arr1[i])
        i+=1
    while j<n:
        if not unionList or unionList[-1]!=arr2[j]:
            unionList.append(arr2[j])
        j+=1
    return unionList

arr1=[1, 2, 3, 4, 4, 5, 5]
arr2=[2, 3, 4]
print(unionLists(arr1, arr2))    
                                                                                                       