class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        candi1 = None
        candi2 = None
        n = len(nums)
        count1 = 0
        count2 = 0

        for num in nums:
            if num == candi1:
                count1 += 1
            elif num == candi2:
                count2 += 1
            elif count1 == 0:
                candi1 = num
                count1 = 1
            elif count2 == 0:
                candi2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        ans = []
        count1 = 0
        count2 = 0

        for num in nums:
            if num == candi1:
                count1 += 1
            elif num == candi2:
                count2 += 1

        if count1 > (n//3):
            ans.append(candi1)
        if count2 > (n // 3):
            ans.append(candi2)

        return ans