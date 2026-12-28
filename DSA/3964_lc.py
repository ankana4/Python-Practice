#3964. Minimum Lights to Illuminate a Road

#Brute-force approach
def minLights(lights):
    n=len(lights)
    visible=[False]*n
    count=0
    for i in range(n):
        if lights[i]>0:
            left=max(0, i-lights[i])
            right=min(n-1, i+lights[i])
            for j in range(left, right+1):
                visible[j]=True
    for i in range(n):
        if not visible[i]:
            pos=min(i+1, n-1)
            left=max(0, pos-1)
            right=min(n-1, pos+1)
            for j in range(left, right+1):
                visible[j]=True
            count+=1
    return count
lights=[0, 2, 0, 0, 0, 0, 0, 0]
print(minLights(lights=lights))                        

#Optimal approach
def minLights(lights):
    n=len(lights)
    diff=[0]*(n+1)
    for i in range(n):
        if lights[i]>0:
            left=max(0, i-lights[i])
            right=min(n-1, i+lights[i])
            diff[left]+=1
            diff[right+1]-=1
    for i in range(1, n):
        diff[i]+=diff[i-1]
    count=0
    i=0
    while i<n:
        if diff[i]>0:
            i+=1
        else:
            count+=1
            i+=3
    return count

lights=[0, 2, 0, 0, 0, 0, 0, 0]
print(minLights(lights=lights))                     