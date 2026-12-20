#706. Intersection of two sorted arrays

def insertionArray(nums1, nums2):
    m=len(nums1)
    n=len(nums2)
    i, j=0, 0
    insertionList=[]
    while i<m and j<n:
        if nums1[i]==nums2[j]:
            insertionList.append(nums1[i])
            i+=1
            j+=1
        elif nums1[i]<nums2[j]:
            i+=1
        else:
            j+=1
    return insertionList                

nums1=[1, 2, 2, 3, 3, 3]
nums2=[2, 3, 3, 4, 5, 7]
print(insertionArray(nums1=nums1, nums2=nums2))

