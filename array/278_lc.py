#278. First Bad Version

#Brute-force approach
# Define the first bad version
bad = 4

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