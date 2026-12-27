#Q1. Maximum Reachable Level©leetcode

def maxLevel(x, fastRate, slowRate, t):
    while x<100:
        if x<70:
            rate=fastRate
        else:
            rate=slowRate
        if t<rate:
            break
        t-=rate
        x+=1
    return x

x=68
fastRate=2
slowRate=5
t=9
print(maxLevel(x, fastRate, slowRate, t))

#Optimal appraoch
def maxLevel(x, fastRate, slowRate, t):
    if x<70:
        gained=min(70-x, t//fastRate)
        x+=gained
        t-=gained*fastRate
    if x>=70:
        x+=t//slowRate
    return min(x, 100)        

x=70
fastRate=2
slowRate=5
t=12
print(maxLevel(x, fastRate, slowRate, t))
