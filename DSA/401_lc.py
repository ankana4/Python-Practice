#401. Binary Watch

#Approach-1
def readBinarywatch(turnedOn):
    result=[]
    for hour in range(0, 12):
        for minute in range(0, 60):
            hour_bits=bin(hour).count("1")
            minute_bits=bin(minute).count("1")
            if hour_bits+minute_bits==turnedOn:
                result.append(f"{hour}:{minute:02d}")
    return result

turnedOn=1
# print(readBinarywatch(turnedOn))      

#Another approach
def countSetBits(n):
    count=0
    while n!=0:
        n=n&(n-1)
        count+=1
    return count

def readBinaryWatch(turnedOn):
    result=[]
    for h in range(12):
        for m in range(60):
            h_bits=countSetBits(h)
            m_bits=countSetBits(m)
            if h_bits+m_bits==turnedOn:
                result.append(f"{h}:{m:02d}")
    return result

turnedOn=1
print(readBinaryWatch(turnedOn=turnedOn))                