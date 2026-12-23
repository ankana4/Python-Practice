#451. Sort Characters By Frequency

#Brute-force approach
def frequencySort(s):
    temp_dict={}
    for i in range(0, len(s)):
        if s[i] not in temp_dict:
            temp_dict[s[i]]=1
        else:
            temp_dict[s[i]]+=1
    rev=''
    while temp_dict:
        max_freq=0
        max_char=''
        for k, v in temp_dict.items():
            if v>max_freq:
                max_freq=v
                max_char=k
        rev=rev+max_char*max_freq
        temp_dict.pop(max_char)
    return rev

s="Aabb"
print(frequencySort(s)) 

#Optimal approach - bucket sort approach
def frequencySort(s):
    temp_dict={}
    for ch in s:
        if ch not in temp_dict:
            temp_dict[ch]=1
        else:
            temp_dict[ch]+=1
    n=len(s)
    buckets=[]
    for _ in range(n+1):
        buckets.append([])
    for k, v in temp_dict.items():
        buckets[v].append(k) 
    rev=[]
    for i in range(n, 0, -1):
        for ch in buckets[i]:
            rev.append(ch*i)
    return ''.join(rev)
s="tree"
print(frequencySort(s))                                           