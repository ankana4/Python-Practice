#1791. Find Center of Star Graph

def findCenter(edges):
    n=len(edges)
    freq={}
    for edge in edges:
        for node in edge:
            if node in freq:
                freq[node]+=1
            else:
                freq[node]=1
    for k, v in freq.items():
        if v==n:
            return k

edges=[[1,2],[2,3],[4,2]]
print(findCenter(edges))