#719. Find K-th Smallest Pair Distance

#Brute-force approach
def smallestDistancePair(nums, k):
    distances = []

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            distances.append(abs(nums[i] - nums[j]))

    distances.sort()

    return distances[k - 1]
nums = [1,3,1]
k = 1
print(smallestDistancePair(nums, k))