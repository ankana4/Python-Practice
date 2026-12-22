#Compare the Triplets

def compareTripltes(a, b):
    a1=0
    b1=0
    for i in range(0, len(a)):
        if a[i]>b[i]:
            a1+=1
        elif a[i]<b[i]:
            b1+=1
        elif a[i]==b[i]:
            a1+=0
            b1+=0
    return[a1, b1]
a=[5, 6, 7]
b=[3, 6, 10]
print(compareTripltes(a, b))
               