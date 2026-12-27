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

            