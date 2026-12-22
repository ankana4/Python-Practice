#Apple and Orange

def countApplesandOranges(s, t, a, b, apples, oranges):
    apple_count=0
    orange_count=0
    for apple in apples:
        pos=a+apple
        if s<=pos<=t:
            apple_count+=1
    for orange in oranges:
        pos=b+orange
        if s<=pos<=t:
            orange_count+=1
    print(apple_count)
    print(orange_count)
    
s=7
t=11
a=5
b=15
apples=[-2,2,1]
oranges=[5,-6]
print(countApplesandOranges(s,t,a,b,apples, oranges))                    