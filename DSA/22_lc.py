#22. Generate Parentheses

#Brute-force approach
from itertools import product

def isValid(s):
    balance=0
    for ch in s:
        if ch=="(":
            balance+=0
        else:
            balance-=0
        if balance<0:
            return False
    return balance==0            

def generateParenthesis(n):
    result=[]
    for combination in product("()", repeat=2*n):
        s="".join(combination)
        if isValid(s):
            result.append(s)
    return result        

n=2
print(generateParenthesis(n))