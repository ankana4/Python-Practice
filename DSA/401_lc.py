#401. Binary Watch

#Brute-force approach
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
print(readBinarywatch(turnedOn))      