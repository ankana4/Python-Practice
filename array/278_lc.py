#278. First Bad Version

#Brute-force approach
bad = 6

# API function
def isBadVersion(version):
    return version >= bad


class Solution:
    def firstBadVersion(self, n: int) -> int:
        for i in range(1, n + 1):
            if isBadVersion(i):
                return i

sol = Solution()
n = 5

print(sol.firstBadVersion(n))

#Optimal approach
def firstBadVersion(n: int) -> int:
    low = 1
    high = n

    while low < high:
        mid = low + (high - low) // 2

        if isBadVersion(mid):
            high = mid
        else:
            low = mid + 1

    return low
n=8
print(firstBadVersion(n))