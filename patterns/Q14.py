'''
A
A B
A B C
A B C D
A B C D E
'''
n = 5
for i in range(1, n+1):
    for j in range(0, i):
        print(chr(65+j), end=" ")
    print()
    
for i in range(0, n):
    for j in range(0, i+1):
        print(chr(65+j), end=" ")
    print()
        