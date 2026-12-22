#Plus Minus

def plusMinus(arr):
    positive, negative, zero=0,0,0
    for num in arr:
        if num>0:
            positive+=1
        elif num<0:
            negative+=1
        else:
            zero+=1
    print(f"{positive:6f}")
    print(f"{negative:6f}")
    print(f"{zero:6f}")                 

arr=[1, 1, 0, -1, -1]
print(plusMinus(arr))    