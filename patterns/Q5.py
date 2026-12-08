'''
*****
****
***
**
*
'''

n = 5
for i in range(n, 0, -1):
    for j in range(0, i):
        print("*", end="")
    print()    

#Trying different approaches
for i in range(6, 1, -1):
    for j in range(1, i):
        print("*", end="")
    print()    