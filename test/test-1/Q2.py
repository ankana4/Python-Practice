#Simple Array Sum
def simpleArraySum(arr):
    sum_of_int=0
    for i in range(len(arr)):
        sum_of_int+=arr[i]
    return sum_of_int

arr=[1, 2, 3, 4, 10, 11]
print(simpleArraySum(arr))    