#Multiply Two Strings

#Brute force approch
def multipleStrings(s1, s2):
    s1=int(s1)
    s2=int(s2)
    product=1
    product=str((s1*s2))
    return product
s1=12
s2=11
print(multipleStrings(s1, s2))