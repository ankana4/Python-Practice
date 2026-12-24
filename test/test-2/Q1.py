#Mark and Toys

def maximumToys(prices, k):
    prices.sort()
    total=0
    count=0
    for i in range(len(prices)):
        if total+prices[i]<=k:
            total+=prices[i]
            count+=1
        else:
            break
    return count

prices=[1, 2, 3, 4]
k=7
print(maximumToys(prices, k))        