#Ice Cream Parlor

#brute-force approach
def icecreamParlour(m, arr):
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i]+arr[j]==m:
                return [i+1, j+1]
arr=[1, 3, 4, 5, 6]
m=6
print(icecreamParlour(m, arr))            

#optimal approach - using hashmap
def icecreamParlour(m, arr):
    seen={}
    for i in range(len(arr)):
        remaining=m-arr[i]
        if remaining in seen:
            return [seen[remaining]+1, i+1]
        seen[arr[i]]=i
arr=[1, 4, 5, 3, 2]
m=4
print(icecreamParlour(m, arr))         