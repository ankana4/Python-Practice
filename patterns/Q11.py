'''
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1

'''
n = 5
start = 1
for i in range(0, n):
    if i%2==0:
        start = 1
    else:
        start = 0
    for j in range(0, i+1):
        print(start, end="")
        start = 1-start
    print()        
    

'''
0 
1 0 
0 1 0 
1 0 1 0 
0 1 0 1 0 

'''
n=5
start=0

for i in range(0, n):
    if i%2==0:
        start=0
    else:
        start=1
    for j in range(0, i+1):
        print(start, end=" ")
        start=1-start
    print()            