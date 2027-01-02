class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        
        lcs = 0
        count = 0

        for num in s:
            if num - 1 not in s:
                curr = num
                count += 1
                while curr+1 in s:
                    count += 1
                    curr = curr + 1
                lcs = max(count, lcs)
            count = 0
        return lcs


        