# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        right = n
        left = 0
        first = -1

        while left <= right:
            mid = (left + right) // 2

            if isBadVersion(mid):
                first = mid
                right = mid - 1
            else:
                left = mid + 1

        return first




        