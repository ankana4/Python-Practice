'''
*
**
***
****
***
**
*
'''
n = 5
for i in range(0, n):
    for j in range(0, i+1):
        print("*", end="")
    for k in range(0, n-i-1):   #Try in different way -> space
        print(" ", end="")    
    print()    

for i in range(0, n):
    for j in range(0, n-i-1):
        print("*", end="")
    print()