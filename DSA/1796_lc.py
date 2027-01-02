#1796. Second Largest Digit in a String

def secondLargest(s):
    digits=set()
    for ch in s:
        if ch.isdigit():
            digits.add(int(ch))
    digits=sorted(digits, reverse=True)
    if len(digits)>=2:
        return digits[1]
    return -1

s="dfa12321afd"
print(secondLargest(s))         