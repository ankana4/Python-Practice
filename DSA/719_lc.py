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


#Binary search + sliding window
def smallestDistancePair(nums, k):
    nums.sort()

    def countPairs(distance):
        count = 0
        left = 0

        for right in range(len(nums)):
            while nums[right] - nums[left] > distance:
                left += 1

            count += right - left

        return count

    low = 0
    high = nums[-1] - nums[0]

    while low < high:
        mid = (low + high) // 2

        if countPairs(mid) < k:
            low = mid + 1
        else:
            high = mid

    return low

nums = [1,3,1]
k = 1
print(smallestDistancePair(nums, k))
